#!/bin/bash
cd scripts
python3 generator.py
cd ..
xdg-open site/index.html
