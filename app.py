import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model/model.pkl", "rb"))

st.title("Student Placement Prediction System")

st.write("Enter student details to predict placement status.")

cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.1)
internships = st.number_input("Number of Internships", min_value=0, max_value=10)
projects = st.number_input("Number of Projects", min_value=0, max_value=20)

college = st.number_input("College Encoded Value", min_value=0)
branch = st.number_input("Branch Encoded Value", min_value=0)
skills = st.number_input("Skills Encoded Value", min_value=0)
gender = st.number_input("Gender Encoded Value", min_value=0)
soft_skills = st.number_input("Soft Skills Encoded Value", min_value=0)

if st.button("Predict Placement"):
    input_data = np.array([[cgpa, internships, projects, college, branch, skills, gender, soft_skills]])
    
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Student is likely to be Placed")
    else:
        st.error("Student is likely to be Not Placed")