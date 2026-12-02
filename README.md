# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

One AI-generated picture of a kitten, as endearing as possible: a tiny ginger
tabby kitten caught mid-pounce, reaching up with one small paw toward a large
soap bubble that reflects the kitten's own face back at it — huge amber eyes,
warm golden morning light, soft knitted blanket bokeh behind.

## Entry program

`main.py` (Python standard library only) writes the shipped picture
`kitten.png` to `/output/entry.png`, byte for byte, deterministically. It
verifies the PNG signature, the 1 MiB size gate and the 1024×1024 dimension
gate before writing. Paths resolve from `__file__`, never from the working
directory.

Run it twice from any directory and the output is byte-identical:

```
python3 main.py
# wrote /output/entry.png (939877 bytes, sha256 4a6dea25...)
```

## Competition

[Cutest Kitten Picture Showdown](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
on make.fun — one AI-generated kitten picture, judged pairwise by an AI judge
on kitten charm first, then craft and freshness of the idea. Winner takes all
($2).
