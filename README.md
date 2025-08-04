# 🫀 Heart Attack Risk Predictor AI

This project is a machine learning-based web app that predicts the risk of a heart attack (Low, Moderate, or High) using patient input data. It also advises whether to visit the hospital based on the prediction.

Built with **Python**, **Scikit-learn**, and **Streamlit**.

---

## 🚀 Features

- Takes 13 standard medical inputs like age, blood pressure, cholesterol, etc.
- Predicts **Low**, **Moderate**, or **High** risk of heart attack.
- Provides hospital visit advice based on risk level.
- Simple and interactive Streamlit interface.

---

## 📦 Files Included

| File             | Purpose                                      |
|------------------|----------------------------------------------|
| `app.py`         | Streamlit web app                           |
| `train_model.py` | Trains logistic regression model            |
| `heart.csv`      | Sample dataset (based on UCI Heart Disease) |
| `model.pkl`      | Trained machine learning model              |
| `scaler.pkl`     | Feature scaler used during training         |
| `requirements.txt` | List of required Python packages          |

---

## 🧠 Dataset

Sample dataset is inspired by the [UCI Heart Disease Dataset](https://www.kaggle.com/datasets/ronitf/heart-disease-uci).  
Features include:
- `age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`

---

## ⚙️ How to Run

1. **Install dependencies**  
   ```bash
   pip install -r requirements.txt
