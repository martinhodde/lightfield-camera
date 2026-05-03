# Lightfield Camera

Synthesizes camera effects in post from a grid of sub-aperture images from the
[Stanford Light Field Archive](http://lightfield.stanford.edu/lfs.html).
Depth-refocusing shifts each sub-image by an amount proportional to its
baseline before averaging. Aperture adjustment selects a circular subset of
views around the center. An interactive mode lets the user click a focal
point and re-renders to that depth.

Full writeup: [martinhodde.com/projects/lightfield-camera](https://martinhodde.com/projects/lightfield-camera/)

## Setup

```
pip install -r requirements.txt
```

The light-field image grids (chess/bunny/jellybeans) are quite large, so they have been ommitted from this repo. Download the corresponding scenes from the
[Stanford Light Field Archive](http://lightfield.stanford.edu/lfs.html)
and place them under `data/<scene>/` (e.g. `data/chess/`).

## Run

```
python main.py
```

A single sweep over the bundled chess light field produces every figure
in the writeup:

- a depth-refocus sweep across α ∈ [-0.4, 0.6], covering
  *Depth Refocusing*
- a series of progressively wider apertures (radii 800–1400), covering
  *Aperture Adjustment*
- an interactive refocus that prompts for a click on the displayed image
  and re-renders to that depth, covering *Interactive Refocusing*

Reads the light-field grid from `data/chess/` and writes outputs to `out/`.
