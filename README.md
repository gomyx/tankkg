# tankkg

Clock page CLK2612251530A, published 2026-12-25 15:30 UTC.

People check whether a tank fits the shelf and forget to ask whether the shelf survives it.

This folder holds `tankkg`, a short script for the weight of the water in a rectangular aquarium, with no packages to install.

## Code

`tankkg.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""tankkg: weight of the water in a rectangular aquarium."""
import sys


def calc(length_cm, width_cm, depth_cm):
    """tankkg takes length_cm, width_cm, depth_cm."""
    return round(length_cm*width_cm*depth_cm/1000, 1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: tankkg.py length_cm width_cm depth_cm")
    tankkg_in = [float(x) for x in sys.argv[1:]]
    print(calc(*tankkg_in), "kg of water")
```
## Quick start

From the folder holding `tankkg.py`, type:

```sh
python3 tankkg.py 80 35 40
```

What `tankkg` writes back:

```
112.0 kg of water
```

The order is length_cm, width_cm, depth_cm; decimals are fine.

## What it does not do

There are no options or config files for `tankkg`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

## Examples

For a quick lookup without running `tankkg`, scan the grid below, holding depth_cm at 40.

| length_cm | width_cm | tankkg says |
|---|---|---|
| 40 | 25 | 40.0 kg of water |
| 40 | 30 | 48.0 kg of water |
| 40 | 35 | 56.0 kg of water |
| 40 | 45 | 72.0 kg of water |
| 40 | 50 | 80.0 kg of water |
| 60 | 25 | 60.0 kg of water |
| 60 | 30 | 72.0 kg of water |
| 60 | 35 | 84.0 kg of water |
| 60 | 45 | 108.0 kg of water |
| 60 | 50 | 120.0 kg of water |
| 80 | 25 | 80.0 kg of water |
| 80 | 30 | 96.0 kg of water |
| 80 | 35 | 112.0 kg of water |
| 80 | 45 | 144.0 kg of water |
| 80 | 50 | 160.0 kg of water |
| 100 | 25 | 100.0 kg of water |
| 100 | 30 | 120.0 kg of water |
| 100 | 35 | 140.0 kg of water |
| 100 | 45 | 180.0 kg of water |
| 100 | 50 | 200.0 kg of water |
| 120 | 25 | 120.0 kg of water |
| 120 | 30 | 144.0 kg of water |
| 120 | 35 | 168.0 kg of water |
| 120 | 45 | 216.0 kg of water |
| 120 | 50 | 240.0 kg of water |

## Terminal session

What a terminal shows when `tankkg` is run over those inputs.

```console
$ python3 tankkg.py 40 25 40
40.0 kg of water
$ python3 tankkg.py 40 30 40
48.0 kg of water
$ python3 tankkg.py 40 35 40
56.0 kg of water
$ python3 tankkg.py 40 45 40
72.0 kg of water
$ python3 tankkg.py 40 50 40
80.0 kg of water
$ python3 tankkg.py 60 25 40
60.0 kg of water
$ python3 tankkg.py 60 30 40
72.0 kg of water
$ python3 tankkg.py 60 35 40
84.0 kg of water
$ python3 tankkg.py 60 45 40
108.0 kg of water
$ python3 tankkg.py 60 50 40
120.0 kg of water
$ python3 tankkg.py 80 25 40
80.0 kg of water
$ python3 tankkg.py 80 30 40
96.0 kg of water
$ python3 tankkg.py 80 35 40
112.0 kg of water
$ python3 tankkg.py 80 45 40
144.0 kg of water
$ python3 tankkg.py 80 50 40
160.0 kg of water
$ python3 tankkg.py 100 25 40
100.0 kg of water
$ python3 tankkg.py 100 30 40
120.0 kg of water
$ python3 tankkg.py 100 35 40
140.0 kg of water
$ python3 tankkg.py 100 45 40
180.0 kg of water
$ python3 tankkg.py 100 50 40
200.0 kg of water
$ python3 tankkg.py 120 25 40
120.0 kg of water
$ python3 tankkg.py 120 30 40
144.0 kg of water
$ python3 tankkg.py 120 35 40
168.0 kg of water
$ python3 tankkg.py 120 45 40
216.0 kg of water
$ python3 tankkg.py 120 50 40
240.0 kg of water
```

## Notes

Glass, gravel and stone are not counted, so the stand must carry more than this. Use the inside water depth.

## As a module

The function behind `tankkg` can be called directly:

```python
>>> from tankkg import calc
>>> calc(80.0, 35.0, 40.0)
112.0
```

