# AI-Based Machine Breakdown Prediction

A beginner-friendly machine breakdown prediction prototype built with **Python, Scikit-learn, Pandas, and Streamlit**. The application uses machine operating information to estimate a demo breakdown-risk category and display the factors that influence the trained model.

> **Important:** This is an educational prototype. The included dataset is synthetic (generated for demonstration), not real factory data. The displayed risk is not a validated real-world failure probability and should not be used to make operational or safety-critical maintenance decisions.

## Features

- Generates a synthetic dataset containing 1,500 machine records.
- Trains a Random Forest classification model.
- Uses operating hours, temperature, vibration, pressure, previous breakdowns, and days since maintenance as input features.
- Provides an interactive Streamlit dashboard.
- Displays an estimated demo risk percentage and LOW, MEDIUM, or HIGH category.
- Shows model-wide feature importance.

## Project structure

```text
ai-machine-breakdown-prediction/
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── README_SETUP.txt
├── dataset/
│   └── machine_data.csv
└── model/
    └── train_model.py
```

The trained model file (`machine_model.joblib`) is created after running the training script; it is not included in the repository.

## Requirements

- Python 3.9 or later
- pip

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-machine-breakdown-prediction.git
cd ai-machine-breakdown-prediction
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

**Windows PowerShell:**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**
```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. (Optional) Generate the demo dataset again

The repository already includes `dataset/machine_data.csv`.

```bash
python generate_data.py
```

### 5. Train the machine breakdown prediction model

```bash
python model/train_model.py
```

This trains the Random Forest model, prints evaluation results, and saves `model/machine_model.joblib`.

### 6. Launch the Streamlit dashboard

```bash
python -m streamlit run app.py
```

Open the local URL printed in your terminal (usually `http://localhost:8501`) in your browser.

## Input features

| Feature | Description |
|---|---|
| Operating hours | Total machine operating hours |
| Temperature (°C) | Machine temperature |
| Vibration | Vibration reading |
| Pressure | Pressure reading |
| Previous breakdowns | Number of previous breakdowns |
| Days since maintenance | Days elapsed since maintenance |

## Technology stack

- Python
- Pandas and NumPy
- Scikit-learn (Random Forest Classifier)
- Joblib
- Streamlit

## Current limitations

- The dataset is synthetic and generated using illustrative rules.
- Model performance on this demo data does not establish performance on real machines.
- The risk categories and suggested actions are demonstration outputs only.
- Real deployment would require representative, properly labelled factory data, domain-expert validation, and ongoing monitoring.

## Future improvements

- Train and evaluate using real, permissioned industrial machine data.
- Add sensor or IoT data integration.
- Compare multiple machine-learning models.
- Improve validation and monitoring.
- Add maintenance history and alert features.

## Contributors

**Team TECH TITANS**

---

Created as an educational project on AI-based predictive maintenance.
