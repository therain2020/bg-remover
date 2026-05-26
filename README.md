# bg-remover

Remove image backgrounds and output transparent PNGs, powered by [rembg](https://github.com/danielgatis/rembg).

## Install

```bash
pip install -r requirements.txt
```

## Usage

Single image:
```bash
python bgremove.py photo.jpg
python bgremove.py photo.jpg -o transparent.png -m isnet-general-use
```

Batch process a directory:
```bash
python bgremove.py ./photos/
python bgremove.py ./photos/ -o ./output/ -r
```

## Models

| Model | Best for |
|---|---|
| `u2net` (default) | General purpose |
| `u2net_human_seg` | Portraits / people |
| `u2netp` | Lightweight, faster |
| `isnet-general-use` | High quality general |
| `isnet-anime` | Anime / illustrations |
| `sam` | Segment Anything |

First run downloads the model (~170MB), cached locally thereafter.
