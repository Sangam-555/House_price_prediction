# House Price Prediction Using Supervised Machine Learning

## Overview
This project demonstrates the use of **supervised machine learning** to predict house prices in the UK. The model is trained using the **Linear Regression algorithm**, which is suitable for regression tasks where the target variable is continuous.

Although the dataset contains **11 input features**, for simplicity and demonstration purposes, only **one feature** has been used for training. Additionally, due to the large size of the dataset, a **random sample of 1000 rows** was selected to train the model efficiently.

This project has been developed as part of my **MSc in Artificial Intelligence and Robotics** at the **University of Hertfordshire** (expected graduation: 2027).

---

## Dataset
- Source: UK House Price Paid Records
- Columns: 11 (various property attributes)
- Sampled Rows for Training: 1000
- Date preprocessing: The "Date of Transfer" column has been converted into numeric format using ordinal encoding.

---

## Features
- Single input feature: `date_ordinal` (numeric representation of the date)
- Target variable: `Price` (house price in GBP)

---

## Model
- Algorithm: **Linear Regression**
- Library: `scikit-learn`
- Performance: Provides predicted house prices based on the selected date.

---

## How to Run
1. Clone the repository:
```bash
git clone https://github.com/Sangam-555/House_price_prediction.git