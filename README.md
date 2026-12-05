# Real Estate Price Prediction using Machine Learning and Django

## Project Overview
This project is a machine learning-based web application designed to predict real estate prices based on property characteristics.

A machine learning model is trained using housing data, and the trained model is integrated into a Django web application to provide price predictions through a web interface.

## Features
The prediction model uses the following property features:
- Area
- Number of Rooms
- Address
- Elevator Availability
- Parking Availability
- Warehouse Availability

## Machine Learning
Several regression algorithms were explored and evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

Random Forest achieved the best performance among the tested models.

### Model Evaluation
The Random Forest model achieved the following results in the reported evaluation:

- **R² Score:** 0.749
- **MAE:** 49,119
- **RMSE:** 131,054

## Web Application
The trained model was integrated into a Django application.

The application:
1. Receives property information from the user.
2. Processes the input features.
3. Uses the trained machine learning model to predict the price.
4. Displays the predicted price on the web interface.

## Technologies
- Python
- Pandas
- NumPy
- Scikit-learn
- Django
- HTML
- CSS
- Joblib / Pickle

## Project Structure
- `PricePredictionModel.pkl` – Trained machine learning model
- `Address_encoder.pkl` – Address encoder
- `columns.pkl` – Model feature columns
- Django application files – Web application implementation

## How to Run
1. Clone the repository.
2. Install the required dependencies.
3. Navigate to the Django project directory.
4. Run database migrations if necessary.
5. Start the development server:

```bash
python manage.py runserver
```

6. Open the application in your browser.

## Purpose
This project demonstrates the integration of machine learning models into a Django web application, from model development and evaluation to deployment in a web-based interface.
