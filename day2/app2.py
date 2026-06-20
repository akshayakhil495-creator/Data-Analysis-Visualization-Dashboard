import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Data Analysis Dashboard", layout="wide")

st.title("📊 Data Analysis & Visualization Dashboard")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())

    st.subheader("Data Types")
    st.write(df.dtypes)

    st.subheader("Statistical Summary")
    st.dataframe(df.describe())

    st.subheader("Missing Values")
    st.dataframe(df.isnull().sum())

    numeric_columns = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    if len(numeric_columns) > 0:

        st.subheader("Visualization")

        chart_type = st.selectbox(
            "Select Chart Type",
            ["Histogram", "Box Plot", "Scatter Plot", "Correlation Heatmap"]
        )

        if chart_type == "Histogram":

            column = st.selectbox(
                "Select Column",
                numeric_columns
            )

            fig, ax = plt.subplots()
            ax.hist(df[column], bins=20)
            ax.set_title(f"Histogram of {column}")

            st.pyplot(fig)

        elif chart_type == "Box Plot":

            column = st.selectbox(
                "Select Column",
                numeric_columns
            )

            fig, ax = plt.subplots()
            sns.boxplot(y=df[column], ax=ax)

            st.pyplot(fig)

        elif chart_type == "Scatter Plot":

            x_col = st.selectbox(
                "X Axis",
                numeric_columns
            )

            y_col = st.selectbox(
                "Y Axis",
                numeric_columns
            )

            fig, ax = plt.subplots()
            ax.scatter(df[x_col], df[y_col])

            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)

            st.pyplot(fig)

        elif chart_type == "Correlation Heatmap":

            fig, ax = plt.subplots(figsize=(8, 5))

            sns.heatmap(
                df[numeric_columns].corr(),
                annot=True,
                cmap="coolwarm",
                ax=ax
            )

            st.pyplot(fig)

else:
    st.info("Upload a CSV file to begin analysis.")