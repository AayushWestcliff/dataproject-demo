import streamlit as st
import pandas as pd
import numpy as np


df = pd.read_csv("data/titanic_cleaned.csv")

if st.checkbox('Show dataframe'):
    st.write("Here is the Titanic dataset:")
    st.dataframe(df)
    
x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)