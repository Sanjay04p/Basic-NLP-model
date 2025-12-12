# NLP Text Classification Project

## Overview

This project focuses on building an NLP text classification model using scikit-learn.
It includes text preprocessing, feature extraction, and training on different classification model inside a TF-IDF pipeline.
The final model is saved as nlp.pkl and served through a Flask API (modelAPI.py).

## Project Contents

##### NB & NLP 1.ipynb: Manual count vectorization and basic preprocessing
##### NB & NLP 2.ipynb: Feature extraction using TF-IDF
##### NB & NLP 3.ipynb: Training the text classification on different model (Logistic Regression, Naive Bayes, Support Vector Classifier)
##### nlp.pkl: Trained TF-IDF + SVC pipeline

## Model Workflow

### 1. Preprocessing
Lowercasing
Removing punctuation and stopwords

### 2. Feature Extraction
Manual count vectorization (exploratory)
TF-IDF vectorization (final model)

### 3. Model Training
Support Vector Classifier
Combined with TF-IDF inside a single scikit-learn pipeline

## Flask API
The project includes a Flask API that loads the trained model and exposes a /predict endpoint to classify text input.
