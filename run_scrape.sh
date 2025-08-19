#! /bin/bash

source /home/chrisl2324/anaconda3/etc/profile.d/conda.sh

conda activate music_ml

cd ~/music_app

python main.py >> /home/chrisl2324/music_app/run.log 2>&1
