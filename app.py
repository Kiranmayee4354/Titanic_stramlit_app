import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("titanic_model.pkl","rb"))

st.title("Titanic Survival Prediction")

pclass = st.selectbox("Passenger Class",[1,2,3])
sex = st.selectbox("Sex (0=Female,1=Male)",[0,1])
age = st.slider("Age",0,80,25)
sibsp = st.number_input("Siblings/Spouse",0,5)
parch = st.number_input("Parents/Children",0,5)
fare = st.number_input("Fare",0.0,500.0)
embarked = st.selectbox("Embarked (0=C,1=Q,2=S)",[0,1,2])

input_data = np.array([[pclass,sex,age,sibsp,parch,fare,embarked]])

if st.button("Predict"):
    
    prediction = model.predict(input_data)

    if prediction == 1:
        st.success("Passenger Survived")
    else:
        st.error("Passenger Did Not Survive")