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

if upload_file is not None:
    df = pd.read_csv(upload_file)

    st.write("### Preview of Data")
    st.write(df.head())

    # check missing values
    st.write("### Missing Values Before Cleaning")
    st.write(df.isnull().sum())

    # fill NaN in specific columns (only if they exist in the file)
    for col in ['station_antwerp', 'station_paris', 'station_london']:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].mean())

    # replace infinite values with NaN
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    # fill remaining NaN in numeric columns with mean
    df.fillna(df.mean(numeric_only=True), inplace=True)

    # outlier removal (3-sigma rule)
    for col in df.select_dtypes(include=[np.number]).columns:
        mean1 = df[col].mean()
        std1 = df[col].std()
        lower, upper = mean1 - 3 * std1, mean1 + 3 * std1
        df = df[(df[col] >= lower) & (df[col] <= upper)]

    st.write("### Cleaned Data (First 5 Rows)")
    st.write(df.head())

    st.write("### Missing Values After Cleaning")
    st.write(df.isnull().sum())