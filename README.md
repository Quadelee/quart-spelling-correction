# quart-spelling-correction
Doctor Doom movie night countdown for Quade, Korte, Lauren and Hayden.

- `index.html`: the page. It opens with a Doctor Doom vs the Avengers fight, then counts down to 6:10 PM Central on Thursday, December 17, 2026.
- `photos.json`: tells the page which photo goes in each circle.
- `photos/`: the four cropped portraits.

- `export/doom-countdown.html`: the whole page in one file, photos included. Open it in any browser or send it to anyone.
- `export/doom-vs-avengers.mp4`: a 15-second video of the opening fight and the countdown, with sound.
- `build_export.py`: rebuilds that file after a change. Run `python3 build_export.py`.

The live page also runs as a Claude artifact. Saving photos from the page and the Install as app button only work there.
