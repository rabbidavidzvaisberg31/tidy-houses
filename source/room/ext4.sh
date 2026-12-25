#!/bin/bash
# outsides of the houses for street.py
cd "$(dirname "$0")"; for h in vic craft villa; do python3 house.py $h --ext & done; wait
