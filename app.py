import streamlit as st
import pickle
import pandas as pd

# Load the scaler model
with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

# Load the logistic regression model
with open('logistic_regression_model.pkl', 'rb') as f:
    model = pickle.load(f)

print("Scaler model and logistic regression model loaded successfully.")

def predict_churn(credit_score, country, gender, age, tenure, balance, products_number, credit_card, active_member, estimated_salary):
    # Create a DataFrame from user input
    data = {'credit_score': [credit_score],
            'age': [age],
            'tenure': [tenure],
            'balance': [balance],
            'products_number': [products_number],
            'credit_card': [credit_card],
            'active_member': [active_member],
            'estimated_salary': [estimated_salary],
            'country_Germany': [1 if country == 'Germany' else 0],
            'country_Spain': [1 if country == 'Spain' else 0],
            'gender_Male': [1 if gender == 'Male' else 0]}
    input_df = pd.DataFrame(data)

    # Preprocess the input using the loaded scaler
    input_scaled = scaler.transform(input_df)

    # Make a prediction using the loaded model
    prediction = model.predict(input_scaled)

    return prediction[0]

st.title("Bank Customer Churn Prediction")

# Input fields for user data
credit_score = st.number_input("Credit Score", min_value=350, max_value=850, value=650)
country = st.selectbox("Country", ['France', 'Germany', 'Spain'])
gender = st.selectbox("Gender", ['Female', 'Male'])
age = st.number_input("Age", min_value=18, max_value=92, value=39)
tenure = st.number_input("Tenure (years)", min_value=0, max_value=10, value=5)
balance = st.number_input("Balance", min_value=0.0, value=76485.89)
products_number = st.number_input("Number of Products", min_value=1, max_value=4, value=2)
credit_card = st.checkbox("Has Credit Card")
active_member = st.checkbox("Is Active Member")
estimated_salary = st.number_input("Estimated Salary", min_value=0.0, value=100090.24)

# Prediction button
if st.button("Predict Churn"):
    # Convert boolean checkboxes to integer (0 or 1)
    credit_card_int = 1 if credit_card else 0
    active_member_int = 1 if active_member else 0

    # Call the prediction function (will be added in the next subtask)
    # result = predict_churn(credit_score, country, gender, age, tenure, balance, products_number, credit_card_int, active_member_int, estimated_salary)
    # st.write(f"The predicted churn status is: {result}")
    pass # Placeholder for the prediction logic

    result = predict_churn(credit_score, country, gender, age, tenure, balance, products_number, credit_card_int, active_member_int, estimated_salary)

    if result == 1:
        st.write("The model predicts that the customer will churn.")
    else:
        st.write("The model predicts that the customer will not churn.")

    result = predict_churn(credit_score, country, gender, age, tenure, balance, products_number, credit_card_int, active_member_int, estimated_salary)

    if result == 1:
        st.write("The model predicts that the customer will churn.")
    else:
        st.write("The model predicts that the customer will not churn.")
