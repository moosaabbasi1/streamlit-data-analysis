import streamlit as st
import pandas as pd
import numpy as np

# adding title of your app
st.title("Moosa Abbasi") 

# adding simple text
st.write("gmail : moosaabbasi862@gmail.com")

# user input 
number = st.slider('Pick a number', 0, 100)
st.write(f"Your number is {number}")

# adding a button
if st.button('Say hello'):
    st.write('Hi, hello')

# add radio button with option 
genre = st.radio(
    "What's your favorite movie genre?",
    ('Comedy', "Drama", 'Documentary')
)
st.write(f"You selected {genre}")

# add the drop down list to the left side
optio = st.sidebar.selectbox(
    'How would you like to be contacted?',
    ('Email', 'Home Phone', "Mobile phone")
)

# add user info
if optio == 'Email':
    st.sidebar.text_input('Enter Your Email Address')
elif optio == 'Home Phone':
    st.sidebar.text_input('Enter Your Home Number')
elif optio == "Mobile phone":
    st.sidebar.text_input('Enter Your WhatsApp Number')

# file uploader
upload_file = st.sidebar.file_uploader("Choose a CSV file", type="csv")

#create a line plot
#ploting
data=pd.DataFrame({
    'first column':list(range(1,11)),
    'second column':np.arange(number,number+10)
})
st.line_chart(data)