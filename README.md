# Naive Bayes Practice Notebooks

This repository contains my practice work for understanding and implementing **Naive Bayes** in Python with Jupyter notebooks.

The notebooks cover:
- Data preparation using the Titanic dataset
- A Naive Bayes implementation from scratch
- Prediction and accuracy evaluation
- A comparison with scikit-learn Naive Bayes models

## Project Files
- `Naive_Bayes.ipynb`: Main notebook with the full workflow
- `helper_functions.py`: Helper functions for preprocessing and encoding
- `data/`: Training/test data used in the notebook
- `environment.yml`: Conda environment specification for reproducible setup

## Goal
The goal of this project is practice and learning, not production deployment.  
I used this notebook to build intuition around how Naive Bayes works step by step.

## Setup
```bash
conda env create -f environment.yml
conda activate naive_bayes
jupyter notebook
```

## Credits
- Titanic dataset: [Kaggle Titanic Competition](https://www.kaggle.com/c/titanic)
- Learning reference that inspired this practice:
  - Blog: [Coding a Naive Bayes Classifier from Scratch](https://www.sebastian-mantey.com/code-blog/coding-a-naive-bayes-classifier-from-scratch-python-p0-full-code)
  - Video series: [YouTube Playlist](https://www.youtube.com/watch?v=7O_cya8q3BA&list=PLPOTBrypY74znqaVZajqfsmFOtLjWGXpn)
