# Credits

## Primitive block

The **Primitive** block in this app (in `docs/index.html`, the `PrimitiveFx`
module and the `primitive` node type) is a JavaScript port of:

**primitive** — Reproducing images with geometric primitives.
<https://github.com/fogleman/primitive>
Copyright (C) 2016 Michael Fogleman. Licensed under the MIT License.

The algorithm (hill-climbing optimiser, shape rasterizers, colour and
difference computation, and the shape types) is adapted from the original Go
source. Thanks to Michael Fogleman for releasing it under a permissive
license.

### Original license (MIT)

```
Copyright (C) 2016 Michael Fogleman

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Poster Mosaic block

The poster tiles in `docs/assets/mosaic/` are 2,400 movie posters (downscaled
to 96×144) from the Kaggle dataset **Movie Genre from its Poster**
(<https://www.kaggle.com/datasets/neha1703/movie-genre-from-its-poster>), whose
poster images come from IMDb. Posters remain the property of their respective
rights holders. The atlas is built with `tools/build_poster_atlas.py`.

The album tiles (`albums-N.jpg`) are 2,400 album covers (downscaled to 120×120)
from the Kaggle dataset **20k Album Covers within 20 Genres**
(<https://www.kaggle.com/datasets/michaeljkerr/20k-album-covers-within-20-genres>),
leaving out its Death Metal folder. The anime tiles (`anime-N.jpg`) are 2,400
anime posters (downscaled to 96×144) fetched from the MyAnimeList image URLs in
**MyAnimeList Top 10,000 Anime**
(<https://www.kaggle.com/datasets/furkanark/myanimelist-top-10000-anime-dataset>),
leaving out ecchi and adult titles. Covers and posters remain the property of
their respective rights holders.
