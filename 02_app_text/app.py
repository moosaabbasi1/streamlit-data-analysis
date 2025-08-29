import streamlit as st
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Title and subheader
st.title("Data Analysis Application")
st.subheader("This is a simple data analysis application made by Moosa Abbasi")

# List of available datasets in seaborn
available_datasets = ['iris', 'titanic', 'tips', 'penguins', 'flights']

# Dropdown to select dataset
dataset_name = st.selectbox("Select a dataset", available_datasets + ['Upload your own'])

# If user selects to upload their own dataset
if dataset_name == 'Upload your own':
    uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("Custom dataset loaded!")
        st.write(df)
    else:
        st.warning("Please upload a CSV file.")
        df = None
else:
    df = sns.load_dataset(dataset_name)
    st.success(f"{dataset_name} dataset loaded!")

# -------------------- Data Cleaning & Summary --------------------
if df is not None:
    # convert dtypes to avoid Arrow issues
    df = df.convert_dtypes()

    # number of rows and columns
    st.write(f"No of rows: {df.shape[0]}, No of columns: {df.shape[1]}")

    # finding missing values
    missing_values = df.isnull().sum()
    st.write("Missing values in each column:")
    st.write(missing_values[missing_values > 0])

    # checking data types 
    st.write("Data types of each column:")
    st.write(df.dtypes)

    # describe the dataset
    st.write("Statistical summary of the data set:")
    st.write(df.describe())

    # filling up missing values 
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            mean_val = df[col].mean()
            # If Int64 dtype, round mean to int
            if pd.api.types.is_integer_dtype(df[col].dtype):
                df[col] = df[col].fillna(round(mean_val)).astype("Int64")
            else:
                # Float dtype: keep decimals
                df[col] = df[col].astype(float).fillna(mean_val)
        else:
            # For categorical/object columns, fill with mode
            if df[col].mode().empty:  # if all NaN
                df[col] = df[col].fillna("Unknown")
            else:
                df[col] = df[col].fillna(df[col].mode()[0])

    st.write("Cleaned dataset:**")
    st.dataframe(df.astype(str))  # ensure Streamlit can handle it
    
    st.write("Statistical summary after cleaning:")
    st.write(df.describe())

    st.write('Correlation Matrix:')
    st.write(df.select_dtypes(include=np.number).corr())

    st.write("Missing values after cleaning:")
    st.write(df.isnull().sum())


    # -------------------- Data Visualization --------------------
    st.subheader("Data Visualization")
    plot_type = st.selectbox("Select plot type", 
                             ["Histogram", "Scatter Plot", "Line Plot", "Box Plot", "Count Plot","Pair Plot"])

if plot_type == "Histogram":
    col = st.selectbox("Select column for histogram", df.select_dtypes(include=np.number).columns)
    fig, ax = plt.subplots()
    sns.histplot(data=df, x=col, kde=True, ax=ax)
    ax.set_title(f"Histogram of {col}")
    st.pyplot(fig)
elif plot_type == "Scatter Plot":
    col1 = st.selectbox("Select X-axis column", df.select_dtypes(include=np.number).columns)
    col2 = st.selectbox("Select Y-axis column", df.select_dtypes(include=np.number).columns)
    hue_col = st.selectbox("Select hue column (optional)", [None] + list(df.select_dtypes(exclude=np.number).columns))
    fig, ax = plt.subplots()
    if hue_col:
        sns.scatterplot(data=df, x=col1, y=col2, hue=hue_col, ax=ax)
    else:
        sns.scatterplot(data=df, x=col1, y=col2, ax=ax)
    ax.set_title(f"Scatter Plot of {col1} vs {col2}")
    st.pyplot(fig)
elif plot_type == "Line Plot":
    col1 = st.selectbox("Select X-axis column", df.columns)
    col2 = st.selectbox("Select Y-axis column", df.select_dtypes(include=np.number).columns)
    fig, ax = plt.subplots()
    sns.lineplot(data=df, x=col1, y=col2, ax=ax)
    ax.set_title(f"Line Plot of {col2} over {col1}")
    st.pyplot(fig)
elif plot_type == "Box Plot":
    col = st.selectbox("Select numeric column for box plot", df.select_dtypes(include=np.number).columns)
    category = st.selectbox("Select category column (optional)", [None] + list(df.select_dtypes(exclude=np.number).columns))
    fig, ax = plt.subplots()
    if category:
        sns.boxplot(data=df, x=category, y=col, ax=ax)
    else:
        sns.boxplot(data=df, y=col, ax=ax)
    ax.set_title(f"Box Plot of {col}")
    st.pyplot(fig)
elif plot_type == "Count Plot":
    col = st.selectbox("Select categorical column for count plot", df.select_dtypes(exclude=np.number).columns)
    fig, ax = plt.subplots()
    sns.countplot(data=df, x=col, ax=ax)
    ax.set_title(f"Count Plot of {col}")
    st.pyplot(fig)
elif plot_type == "Pair Plot":
    hue_col1 = st.selectbox("Select a column to be used as hue", df.columns)
    pairplot_fig=sns.pairplot(df, hue=hue_col1,height=2.5,aspect=1)
    st.pyplot(sns.pairplot(df, hue=hue_col1))
