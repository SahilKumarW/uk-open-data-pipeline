import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

st.set_page_config(
    page_title="UK Open Data Pipeline",
    layout="wide"
)

st.title("UK Government Open Data Pipeline Dashboard")

st.markdown("Automated ETL pipeline demonstration project")

# Database connection
engine = create_engine("sqlite:///database/uk_data.db")

# Load data
df = pd.read_sql("SELECT * FROM travel_data", engine)

# Display dataset
st.subheader("Dataset Preview")
st.dataframe(df)

# Basic analytics
st.subheader("Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

# Plot numeric columns
numeric_cols = df.select_dtypes(include=['number']).columns

if len(numeric_cols) > 0:

    selected_col = st.selectbox(
        "Select Numeric Column",
        numeric_cols
    )

    fig, ax = plt.subplots()

    ax.plot(df[selected_col])

    ax.set_title(f"{selected_col} Trend")

    st.pyplot(fig)

else:
    st.warning("No numeric columns available for plotting.")