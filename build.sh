#!/usr/bin/env bash
set -e

eval "$(conda shell.bash hook)"
conda activate base

rm -rf build
mkdir -p build
cd build
python ../floorplan.py
