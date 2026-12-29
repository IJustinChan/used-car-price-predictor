# Used Car Price Predictor

An end-to-end machine learning project that predicts used car listing prices and provides an interactive Flask web application for generating price estimates from vehicle characteristics.

The final **LightGBM** model achieved a test MAE of **$5,152.11** and an **R² of 0.89**.

**[Live Demo](https://used-car-price-predictor-5cgq.onrender.com/)**

> Note: The application is hosted on Render's free tier and may take a minute to start after a period of inactivity.

## Dataset

The project uses the [Used Car Price Prediction Dataset](https://www.kaggle.com/datasets/taeefnajib/used-car-price-prediction-dataset) from Kaggle, containing 4,009 original vehicle listings.

The model focuses on mainstream and moderately priced premium vehicles. Selected exotic and ultra-luxury brands, specialized models, and listings above $100,000 USD are excluded.

## Methodology

- Clean and filter the dataset, and perform exploratory data analysis.
- Engineer horsepower, engine size, and standardized transmission features.
- Build preprocessing pipelines with imputation, scaling, and one-hot encoding.
- Compare Ridge, KNN, Decision Tree, Random Forest, XGBoost, and LightGBM using five-fold cross-validation on the training portion of a 70/30 train-test split.
- Optimize hyperparameters and perform feature selection.
- Interpret the final model using permutation importance and SHAP.

For detailed analysis and experiments, see the following notebooks:

- [Exploratory Data Analysis](notebooks/01_eda.ipynb)
- [Model Development and Evaluation](notebooks/02_modelling.ipynb)

## Results

LightGBM was selected based on validation MAE. The final model reduced validation MAE by **67.6%** compared with the median-price baseline.

| Metric | Cross-validation | Test set |
| --- | ---: | ---: |
| MAE (USD) | 5,436.38 | **5,152.11** |
| RMSE (USD) | 7,946.98 | **7,405.49** |
| R² | 0.86 | **0.89** |

Model year, horsepower, mileage, engine size, and brand were the most influential predictors.

## Web Application

The Flask application provides an interactive form with dynamic brand and model selection, input validation, and optional engine specifications. Predictions use the saved preprocessing and LightGBM pipeline without retraining.

The application is deployed on Render and can be accessed through the [live demo](https://used-car-price-predictor-5cgq.onrender.com/).

![Web Application Preview](images/app_preview.png)

## Project Structure

```text
used-car-price-predictor/
├── app.py
├── data/
│   └── used_cars.csv
├── images/
│   └── app_preview.png
├── models/
│   └── lightgbm_model.joblib
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_modelling.ipynb
├── src/
│   ├── data_cleaning.py
│   └── prediction.py
├── static/
│   ├── app.js
│   └── style.css
├── templates/
│   └── index.html
├── requirements.txt
├── README.md
├── .python-version
└── .gitignore
```

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/IJustinChan/used-car-price-predictor.git
cd used-car-price-predictor
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the application

```bash
python app.py
```

### 4. Open the application

Navigate to http://127.0.0.1:5000 in your browser.

## Limitations

The model is limited by dataset size, uneven representation of vehicle models, and missing information about vehicle condition, maintenance history, and location. Test results apply to the restricted dataset; predictions may differ from real market or transaction prices, particularly for vehicles outside the evaluated price range.

## Technologies
Python · pandas · NumPy · scikit-learn · LightGBM · XGBoost · SHAP · Matplotlib · Jupyter Notebook · Joblib · Flask · HTML · CSS · JavaScript · Render

