import streamlit as st
import joblib
import numpy as np

model = joblib.load("car_price_model.pkl")

st.title("Employee Salary Predictor")

age = st.number_input("Age", 18, 65)
education = st.selectbox(
    "Education",
    [1,2,3,4]
)

experience = st.number_input("Experience Years",0,40)
performance = st.slider("Performance Rating",1,5)
certifications = st.number_input("Certifications",0,20)
overtime = st.number_input("Overtime Hours",0,100)
remote = st.selectbox("Remote Work",[0,1])
skill_score = st.slider("Skill Score",0,100)

city = st.selectbox(
    "City",
    ["Chennai","Delhi","Hyderabad","Mumbai","Pune"]
)

gender = st.selectbox(
    "Gender",
    ["Female","Male"]
)

department = st.selectbox(
    "Department",
    ["HR","IT","Marketing","Operations","Sales"]
)

job_level = st.selectbox(
    "Job Level",
    ["Lead","Manager","Mid","Senior"]
)

if st.button("Predict Salary"):

    city_chennai = 1 if city == "Chennai" else 0
    city_delhi = 1 if city == "Delhi" else 0
    city_hyderabad = 1 if city == "Hyderabad" else 0
    city_mumbai = 1 if city == "Mumbai" else 0
    city_pune = 1 if city == "Pune" else 0

    gender_male = 1 if gender == "Male" else 0

    dept_hr = 1 if department == "HR" else 0
    dept_it = 1 if department == "IT" else 0
    dept_marketing = 1 if department == "Marketing" else 0
    dept_operations = 1 if department == "Operations" else 0
    dept_sales = 1 if department == "Sales" else 0

    level_lead = 1 if job_level == "Lead" else 0
    level_manager = 1 if job_level == "Manager" else 0
    level_mid = 1 if job_level == "Mid" else 0
    level_senior = 1 if job_level == "Senior" else 0

    x = np.array([[
        age,
        education,
        experience,
        performance,
        certifications,
        overtime,
        remote,
        skill_score,

        city_chennai,
        city_delhi,
        city_hyderabad,
        city_mumbai,
        city_pune,

        gender_male,

        dept_hr,
        dept_it,
        dept_marketing,
        dept_operations,
        dept_sales,

        level_lead,
        level_manager,
        level_mid,
        level_senior
    ]])

    prediction = model.predict(x)

    st.success(f"Predicted Salary: ₹ {prediction[0]:,.2f} Lakh")