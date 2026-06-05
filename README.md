# Credit Risk Prediction System

A machine learning-based web application developed with Python and Flask to predict the credit risk level of applicants.

## Overview

This project uses a Random Forest Machine Learning model to analyze applicant information and determine whether a credit application is considered **Safe** or **Risky**.

The application provides a simple web interface where users can enter financial information and receive an instant prediction. All predictions are stored in a SQLite database for future analysis.

## Features

* Credit risk prediction using Machine Learning
* User-friendly web interface built with Flask
* SQLite database integration
* Random Forest classification model
* Prediction history storage
* Simple and clean Bootstrap design

## Technologies Used

* Python
* Flask
* Pandas
* Scikit-Learn
* SQLite
* Bootstrap 5

## Project Structure

```text
Credit-Risk-Prediction-System
│
├── app.py
├── train_model.py
├── create_database.py
├── save_prediction.py
├── credit_dataset.csv
├── model.pkl
├── credit.db
├── requirements.txt
├── README.md
│
└── templates
    └── index.html
```

## Dataset Features

The model uses the following attributes:

| Feature        | Description                     |
| -------------- | ------------------------------- |
| Income         | Monthly income of the applicant |
| Debt           | Current debt amount             |
| Credit History | 1 = Good, 0 = Poor/None         |
| Age            | Applicant age                   |

## Machine Learning Model

The project uses the **Random Forest Classifier** from Scikit-Learn.

The model is trained using:

* 80% Training Data
* 20% Testing Data
* Random State = 42
* 100 Decision Trees

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Credit-Risk-Prediction-System.git
```

Navigate to the project folder:

```bash
cd Credit-Risk-Prediction-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the database:

```bash
python create_database.py
```

Train the model:

```bash
python train_model.py
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Example Prediction

Input:

* Income: 7000
* Debt: 1000
* Credit History: Good
* Age: 35

Output:

```text
Safe
```

## Future Improvements

* Larger and more realistic datasets
* Advanced feature engineering
* User authentication system
* Prediction dashboard
* Data visualization and reporting

## Author

**Fırat Can Yıldırım**

Software Engineering Student

Fırat University
