# 📊 Customer Churn Prediction Web App

An end-to-end **Machine Learning + Django** web application that predicts whether a customer will churn (leave a service) or not. Users can upload CSV or Excel files and get predictions for multiple customers at once.

---

## 🚀 Features

* 📂 Upload CSV / Excel dataset
* 🤖 Predict customer churn using ML model
* ⚙️ Automatic preprocessing (encoding, scaling, missing values handling)
* 📥 Download output file with predictions
* 🎯 Clean and user-friendly interface

---

## 🧠 Machine Learning Details

* Algorithm: **Random Forest Classifier**
* Preprocessing:

  * Label Encoding (categorical data → numeric)
  * StandardScaler (feature scaling)
  * Handling missing values (e.g., `TotalCharges`)
* Dataset: **Telco Customer Churn Dataset**

---

## 🏗️ Tech Stack

* **Backend:** Django
* **Frontend:** HTML, CSS
* **ML Libraries:** Scikit-learn, Pandas, NumPy
* **File Handling:** Openpyxl

---

## 📊 How It Works

1. User uploads a dataset (.csv / .xlsx)
2. System cleans and preprocesses data
3. Model predicts churn:

   * **0 → Will Stay**
   * **1 → Will Leave**
4. Output file is generated and downloaded

---

## ▶️ How to Run

```bash
pip install django pandas scikit-learn openpyxl
python manage.py migrate
python manage.py runserver
```

Open browser:
http://127.0.0.1:8000/

---

## ⚠️ Important Notes

* Input file must have **same column names as training dataset**
* Supported formats: `.csv`, `.xlsx`
* Avoid missing or incorrect column names

---

## 🚧 Challenges Solved

* Feature mismatch between training and input data
* Handling empty values (`' '`) in dataset
* Supporting both CSV and Excel uploads
* Maintaining consistent preprocessing in deployment

---

## 🔮 Future Improvements

* 📊 Add dashboard with charts
* 🎨 Improve UI using Bootstrap
* 🌐 Deploy project online
* 📈 Show predictions directly on webpage

---

## 👨‍💻 Author

Teja

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
