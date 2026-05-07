# 🚗 Car Resale Price Predictor

An end-to-end Machine Learning project that predicts the resale price of used cars using a Random Forest Regression model, deployed through an interactive Streamlit web application.

---

## 📌 Overview

This project focuses on solving a real-world regression problem:

**Estimating the resale value of a used car based on vehicle specifications and attributes.**

The project demonstrates:

* Data preprocessing
* Feature engineering
* Machine Learning model training
* Model evaluation
* Web app deployment using Streamlit

---

## 🚀 Live Demo

👉 https://car-resale-price-prediction-n4ikg7vojipmhvunwpsou9.streamlit.app/

---

## 📊 Model Performance

### Random Forest Train Metrics

| Metric | Value |
|---|---|
| R² Score | 0.9357 |
| MAE | ₹93,140 |
| MAPE | 12.24% |

### Random Forest Test Metrics

| Metric | Value |
|---|---|
| R² Score | 0.9192 |
| MAE | ₹101,902 |
| MAPE | 13.72% |

### Train vs Test Difference

| Metric | Difference |
|---|---|
| R² Difference | 0.0165 |
| MAE Difference | -₹8,762 |
| MAPE Difference | -1.48% |

> The small train-test gap indicates good generalization with low overfitting.

### 💡 Insights

* Model explains approximately **92% of variance** in used car prices
* Average prediction error is around **13–14%**
* Random Forest performed significantly better than baseline linear models
* Low train-test gap suggests stable model performance

---

## 🧠 ML Pipeline

```text
1. Data Cleaning
2. Train-Test Split
3. Preprocessing
   - Numerical Features → Standard Scaling
   - Categorical Features → Encoding
4. Model Training (Random Forest Regression)
5. Model Evaluation
6. Deployment using Streamlit
```

---

## 🖥️ Web Application

The Streamlit application allows users to:

* Enter vehicle details
* Predict resale prices instantly
* View structured input information

### 📸 Screenshot

![Application Screenshot](car%20price%20prediction.png)

---

## 📁 Project Structure

```text
├── app.py
├── car_price_model.joblib
├── preprocessor.joblib
├── requirements.txt
├── README.md
└── car price prediction.png
```

> Note: The raw dataset used during training is not included in this repository.

---

## ⚙️ Installation

```bash
git clone https://github.com/masterhaji999-debug/car-resale-price-prediction.git
cd car-resale-price-prediction
pip install -r requirements.txt
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

---

## 🧾 Input Features

The model uses the following input features:

* car_name
* vehicle_age
* km_driven
* seller_type
* fuel_type
* transmission_type
* mileage
* engine
* max_power
* seats

---

## 🛠️ Tech Stack

* Python
* scikit-learn
* pandas
* numpy
* matplotlib
* seaborn
* Streamlit
* joblib

---

## ⚠️ Limitations

* The model may occasionally produce predictions that do not fully align with real-world market expectations.

* The model does not consider several real-world factors such as:

  * Vehicle condition
  * Accident history
  * Ownership history
  * City/location-based price differences
  * Specific variants or trim levels

* The model can only handle car names present in the training dataset.

* Predictions for completely unseen car models may be inaccurate due to encoding limitations.

* The application is trained on historical dataset patterns and may not fully reflect current market fluctuations.

---

## 🔮 Future Improvements

* Experiment with advanced boosting models (XGBoost / LightGBM)
* Add prediction confidence intervals
* Improve feature engineering
* Add explainability using SHAP
* Improve UI/UX design
* Deploy using Docker or cloud services

---

## 📌 What I Learned

* Building end-to-end Machine Learning pipelines
* Handling preprocessing using Scikit-learn pipelines
* Evaluating regression models effectively
* Deploying ML applications using Streamlit
* Integrating GitHub with cloud deployment platforms

---

## 👨‍💻 Author

**Haji Ibrahim**  
Aspiring Machine Learning Engineer

GitHub: https://github.com/masterhaji999-debug

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!