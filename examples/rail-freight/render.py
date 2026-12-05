"""Render one demonstration with the same content and engine in both variants."""
import argparse
from io import BytesIO
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen, Request

from fontTools.ttLib import TTFont as FontToolsFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageOps, ImageDraw
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor

HERE = Path(__file__).resolve().parent
W, H = 960, 540
PAPER, INK, SUB, ACCENT, WHITE = "#F5F0E7", "#142523", "#405550", "#226059", "#FFFFFF"
FONT_CHECK = "ӘәҒғҚқҢңӨөҰұҮүҺһІіЁё₸"

def setup_media(directory, download):
    directory.mkdir(parents=True, exist_ok=True)
    expected = json.loads((HERE / "media.json").read_text())
    for name, meta in expected.items():
        path = directory / name
        if not path.exists() and download:
            request = Request(meta["url"], headers={"User-Agent": "SlideArtDirectionDemo/1.0 (educational demo)"})
            with urlopen(request, timeout=35) as reply:
                content = reply.read(16_000_001)
            if len(content) > 16_000_000 or hashlib.sha256(content).hexdigest() != meta["sha256"]:
                raise ValueError(f"Unexpected content for {name}; review and update the source manifest")
            path.write_bytes(content)
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != meta["sha256"]:
            raise ValueError(f"Missing or changed asset: {path}. Verify the media manifest.")
    for name, family, weight in [("Reading", "Onest", 400), ("Strong", "Onest", 650), ("Display", "Lora", 600)]:
        with FontToolsFont(directory / (family + ".ttf")) as variable:
            cmap = variable.getBestCmap()
            assert all(ord(c) in cmap for c in FONT_CHECK), f"Missing glyphs: {family}"
            assert variable["OS/2"].fsType == 0, f"Embedding restricted: {family}"
            static = directory / (name + ".ttf")
            instantiateVariableFont(variable, {"wght": weight}, inplace=False).save(static)
        pdfmetrics.registerFont(TTFont(name, str(static)))

def txt(c, x, y, s, size, font="Reading", shade=INK):
    c.setFillColor(HexColor(shade)); c.setFont(font, size); c.drawString(x, y, s)

def rect(c, x, y, w, h, shade):
    c.setFillColor(HexColor(shade)); c.rect(x, y, w, h, stroke=0, fill=1)

def stroke(c, x, y, w, shade):
    c.setStrokeColor(HexColor(shade)); c.setLineWidth(.8); c.line(x, y, x+w, y)

def credit(c, x, y, row, shade=SUB):
    txt(c, x, y, row["credit"], 9.4, shade=shade)
    w = pdfmetrics.stringWidth(row["credit"], "Reading", 9.4)
    c.linkURL(row["source"], (x,y-3,x+w,y+12), relative=0, thickness=0)

def photo(media, name, w, h, focal, fade=None):
    with Image.open(media/(name+".jpg")) as im:
        im = ImageOps.fit(im.convert("RGB"), (w*2,h*2), Image.Resampling.LANCZOS, centering=focal)
    if fade:
        edge, base_color, width = fade
        mask = Image.new("L", (w*2,h*2))
        d = ImageDraw.Draw(mask)
        for x in range(w*2):
            pos = (x if edge == "left" else w*2-x-1)/(width*2)
            t = min(1., pos)
            d.line((x,0,x,h*2), fill=round(255*(1-t*t*(3-2*t))))
        im = Image.composite(Image.new("RGB", im.size, base_color), im, mask)
    buffer = BytesIO()
    im.save(buffer, format="JPEG", quality=91, optimize=True)
    buffer.seek(0)
    return ImageReader(buffer)

def baseline(c, row, i, media):
    rect(c,0,0,W,H,PAPER)
    txt(c,62,452,row["title"],43,"Display")
    stroke(c,62,412,836,ACCENT)
    if "image" in row:
        c.drawImage(photo(media,row["image"],392,221,(.5,.5)), 506,136,392,221)
        txt(c,62,335,row["body"],17)
        for j,v in enumerate(row.get("crossings",[])):
            txt(c,62,281-j*34,v,17,"Strong")
        credit(c,506,112,row)
    else:
        txt(c,62,335,row["body"],17)
        txt(c,62,255,row["value"]+" "+row["unit"],43,"Strong")
        credit(c,62,42,row)

def directed(c, row, i, media):
    rect(c,0,0,W,H,PAPER)
    if i==0:
        c.drawImage(photo(media,"border",960,540,(.5,.5),("left","#101D24",630)),0,0,W,H)
        stroke(c,68,451,54,"#B7E1D4")
        first, rest = row["title"].split(" ", 1)
        txt(c,68,360,first,75,"Display",WHITE)
        txt(c,68,278,rest,75,"Display",WHITE)
        txt(c,71,217,row["body"],19,shade="#E4F2EE")
        # Contrast under the credit without changing the documentary subject.
        rect(c,55,20,210,25,"#142523");credit(c,68,29,row,"#EDF4F0")
    elif i==1:
        c.drawImage(photo(media,"rail",552,450,(.42,.73),("left",PAPER,119)),408,90,552,450)
        first, rest = row["title"].rsplit(" ", 1)
        txt(c,64,396,first,55,"Display")
        txt(c,64,337,rest,55,"Display")
        txt(c,67,277,row["body"],17)
        for j,v in enumerate(row["crossings"]):
            y=210-j*57
            stroke(c,67,y+29,309,"#90A19B")
            txt(c,67,y,v,24,"Strong",ACCENT)
        credit(c,479,64,row)
    else:
        rect(c,0,0,W,H,"#183633")
        txt(c,69,444,row["title"],33,"Display","#F0F6EF")
        txt(c,55,195,row["value"],227,"Strong","#DCEDB5")
        txt(c,382,214,row["unit"],56,"Display","#F0F6EF")
        stroke(c,70,150,820,"#92A8A4")
        txt(c,71,106,row["body"],21,"Reading","#F0F6EF")
        credit(c,71,47,row,"#CBE1DC")

def revised(c, row, i, media, evidence):
    if i==1:
        directed(c,row,i,media)
        return
    if i==0:
        c.drawImage(photo(media,"border",960,540,(.5,.5),("left","#0D1D25",760)),0,0,W,H)
        first, rest = row["title"].split(" ", 1)
        txt(c,68,384,first,75,"Display",WHITE)
        txt(c,68,302,rest,75,"Display",WHITE)
        txt(c,71,235,row["body"],19,shade="#EDF5F4")
        credit(c,69,37,row,"#F5FAF8")
        return

    rect(c,0,0,W,H,"#183633")
    txt(c,69,443,"More freight went to China",47,"Display","#F0F6EF")
    year=evidence["year"]
    txt(c,71,397,f"Rail freight in {year} • million tonnes",20,shade="#CBE1DC")
    scale=530/20
    for k,direction in enumerate(evidence["directions"]):
        value=float(direction["million_tonnes"])
        y=279-k*101
        txt(c,72,y+34,direction["label"],21,"Strong","#F0F6EF")
        length=value*scale
        rect(c,72,y,length,21,"#DCEDB5" if k==0 else "#A9D1BC")
        txt(c,86+length,y-2,f"{value:.1f}",25,"Strong","#F0F6EF")
    txt(c,72,82,f"About {evidence['total_million_tonnes']} million tonnes in both directions.",19,shade="#ECF4EF")
    credit(c,72,43,row,"#CBE1DC")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--media",type=Path,default=HERE/".media")
    ap.add_argument("--out",type=Path,default=HERE/"out")
    ap.add_argument("--download",action="store_true",help="Fetch just the four fixed public demo inputs")
    args=ap.parse_args()
    setup_media(args.media,args.download)
    args.out.mkdir(parents=True,exist_ok=True)
    brief=json.loads((HERE/"brief.json").read_text())
    slides=brief["slides"]
    variants=[("A",baseline),("B",directed),("C",lambda c,row,i,media: revised(c,row,i,media,brief["revision_evidence"]))]
    for letter, renderer in variants:
        c=Canvas(str(args.out/(letter+".pdf")),pagesize=(W,H),pageCompression=1)
        c.setTitle("Kazakhstan and China");c.setAuthor("Deckinstinct")
        for i,row in enumerate(slides):renderer(c,row,i,args.media);c.showPage()
        c.save()

if __name__=="__main__":
    main()
