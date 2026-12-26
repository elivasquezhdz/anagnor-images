# Builds docs/assets/mosaic/<NAME>-N.jpg, one tile set of the Poster Mosaic block.
# Usage: python3 tools/build_poster_atlas.py <poster_dir> [<poster_dir> ...] docs/assets/mosaic
# Posters: Kaggle "Movie Genre from its Poster" (neha1703/movie-genre-from-its-poster):
# the bundled SampleMoviePosters plus posters fetched from the URLs in MovieGenre.csv.
# Keeps 2:3 posters, drops blank ones, then picks 2400 spread evenly over Lab colour bins.
# Album covers (square): Kaggle "20k Album Covers within 20 Genres" (michaeljkerr/20k-album-covers-within-20-genres):
#   NAME=albums TILE_W=120 TILE_H=120 JPEG_Q=85 python3 tools/build_poster_atlas.py <GAID>/* docs/assets/mosaic
# Anime posters: image_url column of anime.csv in Kaggle "MyAnimeList Top 10,000 Anime"
# (furkanark/myanimelist-top-10000-anime-dataset), 5500 most popular saved as <anime_id>.jpg, minus Ecchi/Erotica/Hentai and Music/PV/CM:
#   NAME=anime JPEG_Q=85 python3 tools/build_poster_atlas.py <dir> docs/assets/mosaic
# Env: NAME = sheet prefix (default posters), TILE_H = tile height (default 1.5 × TILE_W).
# Tile size: TILE_W env var (default 96 → 96×144), JPEG quality: JPEG_Q (default 82; the shipped atlas was re-sliced to 20×10 sheets at 88).
import sys,os,glob,random,json
import numpy as np
from PIL import Image
src=sys.argv[1:-1]; out=sys.argv[-1]
TW=int(os.environ.get('TILE_W','96')); TH=int(os.environ.get('TILE_H',TW*3//2)); NAME=os.environ.get('NAME','posters'); AR=TW/TH; N=2400; COLS,ROWS=20,10
files=[]
for d in src: files+=sorted(glob.glob(os.path.join(d,'*.jpg')))
seen=set(); tiles=[]
def lab(rgb):
    c=rgb/255.0; c=np.where(c>0.04045,((c+0.055)/1.055)**2.4,c/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz=c@M.T/np.array([0.95047,1,1.08883]); f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.array([116*f[1]-16,500*(f[0]-f[1]),200*(f[1]-f[2])])
for f in files:
    key=os.path.basename(f).split('.')[0]
    if key in seen: continue
    try: im=Image.open(f).convert('RGB')
    except Exception: continue
    w,h=im.size
    if w<100 or not (0.9<w/h/AR<1.125): continue
    # cover-crop to the tile shape
    tw=min(w,h*AR); th=tw/AR; l=(w-tw)/2; t=(h-th)/2
    im=im.crop((round(l),round(t),round(l+tw),round(t+th))).resize((TW,TH),Image.LANCZOS)
    a=np.asarray(im,dtype=np.float32)
    if a.std()<12: continue          # blank / placeholder
    seen.add(key); tiles.append((im,lab(a.reshape(-1,3).mean(0))))
print('usable',len(tiles))
random.seed(3); random.shuffle(tiles)
bins={}
for im,L in tiles:
    k=(int(L[0]//12),int((L[1]+128)//16),int((L[2]+128)//16)); bins.setdefault(k,[]).append(im)
pick=[]; lists=list(bins.values())
while len(pick)<N and any(lists):
    for l in lists:
        if l and len(pick)<N: pick.append(l.pop())
print('picked',len(pick),'bins',len(bins))
random.shuffle(pick)
os.makedirs(out,exist_ok=True)
per=COLS*ROWS; ns=(len(pick)+per-1)//per
for s in range(ns):
    sh=Image.new('RGB',(COLS*TW,ROWS*TH))
    for j,im in enumerate(pick[s*per:(s+1)*per]): sh.paste(im,((j%COLS)*TW,(j//COLS)*TH))
    sh.save(os.path.join(out,f'{NAME}-{s}.jpg'),quality=int(os.environ.get('JPEG_Q','82')),optimize=True,progressive=False)  # baseline + small sheets: iPhone Safari fails to decode big progressive ones
json.dump({'tileW':TW,'tileH':TH,'cols':COLS,'rows':ROWS,'sheets':ns,'count':len(pick)},open(os.path.join(out,'meta.json' if NAME=='posters' else f'{NAME}.json'),'w'))
print(ns,'sheets')
