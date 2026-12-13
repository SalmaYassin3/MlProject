# Student Performance Prediction – End-to-End ML Project

## Project Overview

This project focuses on predicting students' exam scores using machine learning. It covers the end-to-end machine learning workflow, from data exploration and preprocessing to model training, evaluation, and deployment through a web application.

The application allows users to enter student information and receive a predicted exam score.

It uses **Streamlit** for the frontend and **FastAPI** for the backend, which serves predictions using a trained Scikit-learn pipeline.

## Features

- Exploratory Data Analysis (EDA) to understand the dataset and identify patterns.
- Data preprocessing, including handling missing values, encoding categorical features, and scaling numerical features.
- Machine learning model training and evaluation.
- A Scikit-learn pipeline combining preprocessing and prediction.
- FastAPI backend with input validation and prediction endpoints.
- Streamlit interface for entering student information and displaying predictions.
- Logging for tracking application events and errors.

## Dataset

This project uses the **Student Performance Factors** dataset from Kaggle.

- **Source:** [Student Performance Factors – Kaggle](https://www.kaggle.com/datasets/ayeshaseherr/student-performance)
- **Target variable:** `Exam_Score`
- **Task:** Regression – predicting students' exam scores based on academic, personal, and environmental factors.

To obtain the dataset:

1. Visit the Kaggle dataset page linked above.
2. Download the dataset.
3. Place the CSV file inside the project's `data/` directory.
4. Make sure the file path used in the notebooks matches the downloaded file's location.

The dataset is referenced through its original Kaggle source rather than redistributed in this repository. Please check its license before including a copy in the repository.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Testing | Swagger UI, Requests |
| Development Tools | Jupyter Notebook, VS Code, Git, GitHub |

## Machine Learning Workflow

The project follows these main steps:

1. **Exploratory Data Analysis:** Analyzing the dataset, understanding feature distributions, identifying patterns, and investigating data quality issues.
2. **Data Preprocessing:** Preparing numerical and categorical features using imputation, scaling, and encoding techniques.
3. **Model Training:** Training and evaluating machine learning models to predict students' exam scores.
4. **Model Evaluation:** Assessing model performance using metrics such as MAE, RMSE, and R².
5. **Model Saving:** Saving the selected model together with its preprocessing pipeline using Joblib.
6. **Deployment:** Integrating the trained pipeline into a FastAPI backend and connecting it to a Streamlit frontend.

## Project Structure

```text
student-performance-prediction-ml/
│
├── backend/
│   ├── main.py
│   ├── schemas.py
│   └── __init__.py
│
├── data/
│
├── logs/
│
├── notebook/
│   ├── EDA.ipynb
│   ├── Model_Training.ipynb
│   └── models/
│       └── student_score_best_model.pkl
│
├── src/
│   ├── __init__.py
│   ├── exception.py
│   └── logger.py
│
├── tests/
│   └── test_api.py
│
├── app.py
├── requirements.txt
├── setup.py
├── .gitignore
└── README.md
```

## Application Architecture

The application consists of three main components:

1. **Streamlit Frontend:** Collects student information through an interactive interface.
2. **FastAPI Backend:** Receives prediction requests, validates the input using Pydantic, and processes the request.
3. **Machine Learning Pipeline:** Loads the saved preprocessing and prediction pipeline and generates the predicted exam score.

### Prediction Flow

```text
User Input
    |
    v
Streamlit Frontend
    |
    | HTTP POST Request
    v
FastAPI Backend
    |
    v
Input Validation (Pydantic)
    |
    v
Saved ML Pipeline
    |
    v
Predicted Exam Score
    |
    v
Streamlit Displays Result
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SalmaYassin3/student-performance-prediction-ml.git
cd student-performance-prediction-ml
```
### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application

The frontend and backend run as separate services. Open two terminals from the project root and activate the virtual environment in both.

### Terminal 1: Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

FastAPI interactive documentation:

`http://127.0.0.1:8000/docs`

### Terminal 2: Start the Streamlit Frontend

```bash
streamlit run app.py
```

Streamlit will provide a local URL where you can access the application.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the API is running. |
| GET | `/health` | Checks API health and model loading status. |
| POST | `/predict` | Receives student information and returns a predicted exam score. |
| GET | `/docs` | Opens the interactive Swagger API documentation. |

## Model Artifact

The trained model pipeline is saved at:

```text
notebook/models/student_score_best_model.pkl
```

The saved pipeline includes both preprocessing and the trained prediction model, allowing the backend to process new student inputs consistently with the training workflow.

## Future Improvements

- Experiment with additional machine learning algorithms and improve model performance.
- Add more comprehensive automated API tests.
- Improve the user interface and prediction result visualization.
- Containerize the application using Docker.
- Deploy the application to a cloud platform.

---

**Author:** Salma Yassin