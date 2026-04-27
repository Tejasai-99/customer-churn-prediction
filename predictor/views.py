import pandas as pd
import pickle
import os
from django.shortcuts import render
from django.http import HttpResponse

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load model files
model = pickle.load(open(os.path.join(BASE_DIR, 'predictor/model.pkl'), 'rb'))
scaler = pickle.load(open(os.path.join(BASE_DIR, 'predictor/scaler.pkl'), 'rb'))
encoders = pickle.load(open(os.path.join(BASE_DIR, 'predictor/encoders.pkl'), 'rb'))


def home(request):
    return render(request, 'index.html')


def upload_file(request):
    if request.method == 'POST' and request.FILES['file']:
        file = request.FILES['file']

        # ==============================
        # 1. Read File
        # ==============================
        if file.name.endswith('.xlsx'):
            df = pd.read_excel(file, engine='openpyxl')
        elif file.name.endswith('.csv'):
            df = pd.read_csv(file)
        else:
            return HttpResponse("Unsupported file format")

        # ==============================
        # 2. Handle Missing Values
        # ==============================
        df = df.replace(' ', pd.NA)

        if 'TotalCharges' in df.columns:
            df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
            df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)

        # ==============================
        # 3. Remove unwanted columns
        # ==============================
        if 'customerID' in df.columns:
            df = df.drop('customerID', axis=1)

        if 'Churn' in df.columns:
            df = df.drop('Churn', axis=1)

        # ==============================
        # 4. Encoding
        # ==============================
        for col, le in encoders.items():
            if col in df.columns:
                df[col] = le.transform(df[col])

        # ==============================
        # 5. Match column order
        # ==============================
        df = df[scaler.feature_names_in_]

        # ==============================
        # 6. Scaling
        # ==============================
        df_scaled = scaler.transform(df)

        # ==============================
        # 7. Prediction
        # ==============================
        predictions = model.predict(df_scaled)

        df['Prediction'] = predictions

        # ==============================
        # 8. Save output file
        # ==============================
        output_path = os.path.join(BASE_DIR, 'predictor/output.xlsx')
        df.to_excel(output_path, index=False)

        # ==============================
        # 9. Download response
        # ==============================
        with open(output_path, 'rb') as f:
            response = HttpResponse(
                f.read(),
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            response['Content-Disposition'] = 'attachment; filename=output.xlsx'
            return response

    return render(request, 'index.html')