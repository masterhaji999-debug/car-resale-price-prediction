# 🚗 Car Resale Price Predictor

An end-to-end Machine Learning project that predicts the resale price of used cars using a Random Forest model, with an interactive Streamlit web application.

---

## 📌 Overview

This project focuses on solving a real-world regression problem:
**estimating the resale value of a car based on its features.**

It demonstrates:

* Data preprocessing
* Feature engineering
* Model training & evaluation
* Deployment using a web interface

---

## 🚀 Live Demo

👉 *( your deployed link here )*

---

## 📊 Model Performance

| Metric   | Train  | Test    |
| -------- | ------ | ------- |
| R² Score | 0.9344 | 0.9213  |
| MAE (₹)  | 92,290 | 105,873 |
| MAPE (%) | 12.14% | 14.14%  |

> Note: These metrics describe the model performance from the original training run. The raw dataset used for training is not included in this repository, so the results cannot be reproduced from the current files alone.

### 💡 Insights

* Model explains **~92% of variance** in car prices
* Average prediction error is **~14%**
* Very small train-test gap → **good generalization (low overfitting)**

---

## 🧠 ML Pipeline

```text
1. Data Cleaning
2. Train-Test Split
3. Preprocessing
   - Numerical → Scaling
   - Categorical → Encoding
4. Model Training (Random Forest)
5. Evaluation
6. Deployment (Streamlit)
```

---

## 🖥️ Web Application

The project includes a Streamlit app where users can:

* Input car details
* Get instant price prediction
* View structured input data

### 📸 Screenshot

👉 *![alt text](<car price prediction.png>)*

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

> Note: The raw dataset file is not included in this repo. The Streamlit app derives supported dropdown values from the saved preprocessor artifact.

---

## ⚙️ Installation

```bash
git clone https://github.com/masterhaji999-debug/car-resale-price-predictor.git
cd car-resale-price-predictor
pip install -r requirements.txt
```

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

---

## 🧾 Input Features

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
* pandas, numpy
* matplotlib,seaborn
* Streamlit
* joblib

---

## ⚠️ Limitations

* The model may occasionally produce **logically inconsistent predictions**
  (e.g., an older car being priced higher than a newer one).

* The model does not consider several real-world factors such as:

  * Car condition (accidents, wear and tear)
  * Location or city-based price variation
  * Ownership history
  * Specific car variant or trim level

* The model can only handle **car names that were present in the training dataset**.
  Predictions for unseen or new car models may be inaccurate or may fail due to encoding limitations.

* The Streamlit application restricts input to **available car names from the dataset**,
  so users cannot enter new or unseen car models through the interface.

* The model is trained only on **historical dataset patterns**, and may not fully reflect current market trends or price fluctuations.


---

## 🔮 Future Improvements

* Try advanced models (XGBoost / LightGBM)
* Add prediction confidence range
* Improve feature engineering
* Add explainability (SHAP)
* Deploy to cloud

---

## 📌 What I Learned

* Building an end-to-end ML pipeline
* Handling preprocessing with pipelines
* Evaluating regression models properly
* Deploying ML models using Streamlit

---

## 👨‍💻 Author

**Haji Ibrahim**  
Aspiring Machine Learning Engineer  
GitHub: https://github.com/masterhaji999-debug
---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
