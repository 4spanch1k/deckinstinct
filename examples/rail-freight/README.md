# Rail freight demo

Small visual comparison with **one three-slide brief**. A and B use the same copy, source facts, photos, fonts and renderer. Both preserve all facts; only art direction changes. These are authored layouts to illustrate the rules, not independent agent runs. Do not interpret the demo as a benchmark.

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r examples/rail-freight/requirements.txt
python examples/rail-freight/render.py --download
```

The script outputs A.pdf, B.pdf and C.pdf under `examples/rail-freight/out`. It can run offline with the original four inputs using `--media /path/to/media`. Downloads are limited to the listed inputs and verified with SHA-256. If a source changes, review the new asset before updating the digest.

## What changes

- **Cover:** fixed image slot → photo that fills the slide with a protected readable text area. `crop-for-subject`, `layer-with-purpose`.
- **Rail crossings:** same image slot → larger composition around the track's vanishing point, with names aligned independently. `mood-to-detail`, `split-attention`.
- **Results:** answer in a uniform column → one typographic focal value, with plain unit, place, period and source nearby. `one-metric`, `quiet-evidence`.

## After feedback: variant C

The cover loses the decorative short line and credit panel. The closing slide now has a job: compare both directions on a shared zero baseline, label the period and unit, and retain the total as context. Rounded amounts (19.9 and 12.1 million tonnes) follow the same embassy source. C adds evidence, so it is **not** part of the same-content A/B comparison.

## Credits

- Mountains: NASA, [Snow-covered mountains along the Kazakhstan–China border](https://www.nasa.gov/image-article/snow-covered-mountains-along-kazakhstan-china-border/). Cover crop/gradient is a presentation treatment; no endorsement implied. [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).
- Railway: [Yaohua2000, Western-most end of Northern Xinjiang Railway](https://commons.wikimedia.org/wiki/File:Western-most_end_of_Northern_Xinjiang_Railway.jpg), 26 April 2006, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Resized, cropped and faded in the layouts; the adapted image remains under CC BY-SA 3.0. The rail photograph is historical, not current evidence of traffic.
- Figures and crossing names: [Embassy of Kazakhstan in China](https://www.gov.kz/org/mfa-beijing/activities/2110?lang=en), 2024 rail cargo.
- Fonts: [Lora](https://github.com/google/fonts/tree/main/ofl/lora) and [Onest](https://github.com/google/fonts/tree/main/ofl/onest), SIL Open Font License 1.1. Fonts are fetched for local PDF embedding; files are not committed.
