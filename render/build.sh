#!/bin/bash
set -eu
mkdir -p ../frames
node render/poses.mjs
python render/maps.py
g++ -O3 -ffast-math -fopenmp render/cut.cpp -o ../cut
OMP_NUM_THREADS=6 ../cut
