
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

# Load saved model
model = joblib.load("model/best_model.pkl")

# Load dataset
df = pd.read_csv("dataset/software_projects.csv")

# Page configuration
st.set_page_config(
    page_title="Software Effort Estimator",
    page_icon="💻",
    layout="wide"
)

st.title("Software Project Effort Estimator")
st.write("Predict software development effort using Polynomial Regression.")

st.divider()

# User inputs
st.subheader("Enter Project Details")

col1, col2 = st.columns(2)

with col1:
    function_points = st.number_input(
        "Function Points",
        min_value=1,
        max_value=2000,
        value=250
    )

with col2:
    team_size = st.number_input(
        "Team Size",
        min_value=1,
        max_value=100,
        value=5
    )

# Prediction
if st.button("Estimate Project Effort"):

    input_data = pd.DataFrame({
        "Function_Points": [function_points],
        "Team_Size": [team_size]
    })

    prediction = model.predict(input_data)[0]

    st.success("Effort Estimation Completed!")

    st.metric(
        "Predicted Effort",
        f"{prediction:.2f} Person-Months"
    )

    # Generate fitted curve
    fp_range = np.linspace(
        df["Function_Points"].min(),
        df["Function_Points"].max(),
        200
    )

    plot_data = pd.DataFrame({
        "Function_Points": fp_range,
        "Team_Size": team_size
    })

    curve = model.predict(plot_data)

    # Actual projects near selected team size
    nearby = df[
        abs(df["Team_Size"] - team_size) <= 1
    ]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.scatter(
        nearby["Function_Points"],
        nearby["Effort"],
        alpha=0.5,
        label="Actual Projects"
    )

    ax.plot(
        fp_range,
        curve,
        linewidth=2,
        label="Polynomial Regression Curve"
    )

    ax.scatter(
        function_points,
        prediction,
        color="red",
        s=120,
        label="Your Project",
        zorder=5
    )

    ax.set_xlabel("Function Points")
    ax.set_ylabel("Effort (Person-Months)")
    ax.set_title("Project Effort Prediction Curve")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

    st.caption(
        "The fitted curve represents predictions "
        "for your selected team size."
    )
