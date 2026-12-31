# anagnor-images

**anagnor** is a node-based image-filter playground that runs entirely in the
browser — images are never uploaded to any server. Instead of tabs and
sections, each image process is a **block** you drag onto a canvas and wire
together; the output of one block flows along the connections into the next.

🌐 **Live page:** https://elivasquezhdz.github.io/anagnor-images/
(published from `docs/` via GitHub Actions on push to `main`)

The filter algorithms are ported from the
[image-filters](https://github.com/elivasquezhdz/image-filters) project; the
node-graph editor around them is new.

## How it works

- **Drag a block** from the top bar onto the canvas (or click it to drop one in).
- **Connect blocks** by dragging from a block's **right** dot (output) to another
  block's **left** dot (input).
- **Click a block** to reveal its parameters and adjust them — the preview updates
  live and flows downstream.
- **Pan** by dragging the empty canvas, **zoom** with the scroll wheel, and click a
  wire to remove it.
- **Replace a block** with the **⇄** button in its header: pick another type and it
  takes the same place, keeping the connections that fit.
- Every block previews its own output, so you can **download a PNG** from any block.

## Blocks

| Block | Inputs | What it does |
|-------|:------:|--------------|
| 🖼️ **Image** | 0–1 | The source. Uses a built-in sample until you upload your own; rotate in 90° steps. Its optional **Mask** input cuts the picture out: keep the foreground or background, and make the rest transparent, black or white. The mask can come from the same image through a Mask Selector. |
| 🌠 **Long Exposure** | – | Turns a video into one long-exposure photo, adding light in linear space: **Average** (silky water, crowds vanish), **Light trails** (brightest value per pixel) or a mix. Pick the range, number of sampled frames and exposure. Works best on tripod footage; output up to 1600 px. |
| 📐 **Crop & Straighten** | 1 | iOS-Photos-style orientation — Straighten (roll), Vertical (pitch) and Horizontal (yaw) perspective, with auto-fill zoom to hide empty corners — then crop by edge insets and aspect ratio. |
| 🌈 **Chroma Shift** | 1 | Offsets two colour channels for an RGB-glitch / aberration look (recursive iterations). |
| 〰️ **Wave Slice** | 1 | Cuts the image into vertical or horizontal slices of selectable thickness and shifts each along a sine wave (frequency, magnitude, phase). Pixels pushed off one edge wrap back in on the opposite edge. |
| 🪣 **Fill** | 1 | Replicates an edge row/column across a rectangular region — plus diagonal and combined-corner modes. *Transparency* lets the original show through the filled colours. |
| 🪞 **4-Way Collage** | 1 | Mirrored 2×2 mosaic sliced and interleaved into a kaleidoscope. |
| 🎨 **Color Grade** | 1 | A full Lightroom-style develop panel (exposure, tone, colour grade, grain, vignette, black & white…) with presets: **Vampire**, **Mono**, **Noir** and **Silvertone**. |
| 🧍 **Foreground / Background** | 1 | Segments the subject with [MediaPipe Selfie Segmentation](https://google.github.io/mediapipe/solutions/selfie_segmentation) (runs in-browser) and applies an operation to the **foreground** or the **background**: invert, collage, chroma, low-res, fill or blur. |
| 🎬 **Poster Mosaic** | 1 | Photomosaic: rebuilds the image from 2,400 movie posters ([IMDb](https://www.kaggle.com/datasets/neha1703/movie-genre-from-its-poster)), album covers ([Discogs](https://www.kaggle.com/datasets/michaeljkerr/20k-album-covers-within-20-genres)) or anime posters ([MyAnimeList](https://www.kaggle.com/datasets/furkanark/myanimelist-top-10000-anime-dataset)). Each cell gets the tile whose colour layout (Lab) matches best, with a no-repeat radius and optional colour blend. High-res output — up to ~12000 px wide. |
| 📚 **Layers** | 2–5 | Stacks images like a photo editor: blend mode, opacity, size and position per layer, plus *Clip to the layer below* (a clipping mask). Defaults give a double exposure: cut-out portrait in port 1, landscape in port 2. |
| 🧩 **Boxes** | 2–5 | Splits each image into an `N×N` grid and interleaves the cells between images. |
| 🎛️ **Channel Merge** | 1–6 | **Real channels**: takes the red, green and blue channels from different images (C/Y/M inputs give two channels each). **Tint**: tints each input by luminance into a colour layer (R/G/B/C/Y/M) and adds them (additive light). |
| 👁️ **Preview** | 1 | A larger preview + download for the end of a pipeline. |

> **Note:** the *Foreground / Background* block was called *Person / Background* in
> the original image-filters app. It's the same in-browser segmentation model.

## Structure

```
docs/index.html   → the app (published to GitHub Pages)
docs/vendor/selfie/ → MediaPipe Selfie Segmentation model, hosted locally
.github/workflows/pages.yml → deploys docs/ to GitHub Pages
```

## Local development

The site is a single static file with no build step:

```bash
cd docs && python3 -m http.server 8000
# open http://localhost:8000
```

## Publishing (GitHub Pages)

The site deploys automatically with GitHub Actions on every push to `main`
(see [`.github/workflows/pages.yml`](.github/workflows/pages.yml)). GitHub Pages
must be configured with the **GitHub Actions** source in the repository settings.
