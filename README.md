# Default Data Analysis

A structured machine learning and data analysis template featuring exploratory data analysis (EDA), classic supervised and unsupervised machine learning model training and evaluation, reinforcement learning experiments, and an interactive Plotly Dash web application. Everything customized to my liking.

## Repository Structure

```
default_data_analysis/
├── archive/                        # Legacy scripts, old experiments, and deprecated files
├── dash/                           # Interactive web dashboard application
│   ├── static/                     
│   └── dash_app.py                 
├── data/                           # Raw, interim, and processed datasets
├── notebooks/                      
│   ├── classification.ipynb        # Supervised classification 
│   ├── EDA_categorical.ipynb       # Exploratory analysis of categorical features
│   ├── EDA_numerical.ipynb         # Exploratory analysis of numerical features
│   └── reinforcement_learning.ipynb# RL environment setup and agent training
├── src/                            # Reusable Python source modules
│   ├── data_loader.py              # Data ingestion and I/O utilities
│   ├── data_preprocessing.py       # Cleaning, feature engineering, and transformations
│   └── methods.py                  # Core modeling, training, and evaluation functions
├── .gitignore                  
├── README.md                       
└── requirements.txt         
```

## Getting Started

Clone the git repository
```
git clone ...
```

Create virtual environment
```
python -m venv {name of your virtual environment}
```
if that does not work (python is not found but you definitely have python) try python3 instead of python

actiavte
```
source .venv/bin/activate
```

istall required libraries
```
pip install -r requirements.txt
```
delete the libraries and files beforehand so you do not install unnecessary packages.

## Data

### Fungitastic
[Kaggle](https://www.kaggle.com/datasets/picekl/fungitastic)
The tabular metadata includes 30+ columns combining taxonomy (scientificName, kingdom, phylum, class), substrate/location fields (metaSubstrate, region, district, biogeographicalRegion), elevation, and multi-word descriptive fields like habitat (such as "Mixed woodland (with coniferous and deciduous...").

### Palmer Penguins

A clean 344-row ecological dataset dominated by numeric measurements (bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g, and year) paired with categorical variables like species, island, and sex



## Sources

[1] https://www.geeksforgeeks.org/data-analysis/exploratory-data-analysis-in-python/   
[2] https://github.com/mcnakhaee/palmerpenguins  