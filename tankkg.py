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
