import streamlit as st
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt

st.title("Welcome to sample form!")

st.text_input("Enter full name")
st.text_input("Enter College Registration ID")

box = st.checkbox("Are you Student")
if box:
    st.selectbox("Enter your Branch", ["ETC", "EE", "ME", "CV", "CSE", "CSD", "CTECH"])
else:
    st.radio("Current Status", ["Intern", "Associate Professor", "Professor", "PhD holder"])


x = np.random.rand(100)
y = np.random.rand(100)

