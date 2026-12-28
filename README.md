
# Case Study 65
## Software Project Effort Estimator: Straight Line vs Polynomial

### 1. Project Overview

This project aims to estimate software development effort in person-months based on Function Points and Team Size using Machine Learning regression techniques.

A synthetic dataset containing 300 software projects is generated and used to compare Linear Regression and Polynomial Regression models.

### 2. Objectives

- Generate a synthetic dataset of 300 software projects.
- Implement Linear Regression using Scikit-Learn.
- Implement Polynomial Regression with degrees 2 and 3.
- Compare models using MAE, MSE and R2 Score.
- Select the best-performing regression model.
- Visualize fitted curves using Matplotlib.
- Deploy the model using Streamlit.

### 3. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-Learn
- Streamlit
- Joblib
- Jupyter Notebook

### 4. Dataset Description

The dataset contains 300 synthetic software projects.

Features:

1. Function_Points – Measures the functional size of the software.
2. Team_Size – Number of developers working on the project.
3. Effort – Estimated development effort in person-months.

### 5. Model Comparison

Three models were evaluated using an 80:20 train-test split.

| Degree | MAE | MSE | R2 Score |
|---|---:|---:|---:|
| 1 | 14.3871 | 332.5274 | 0.8768 |
| 2 | 2.6002 | 12.0168 | 0.9955 |
| 3 | 2.6792 | 12.7930 | 0.9953 |

### 6. Final Model Selection

Polynomial Regression with Degree 2 was selected because it achieved:

- Lowest MAE: 2.6002
- Lowest MSE: 12.0168
- Highest R2 Score: 0.9955

Degree 3 did not improve the test results. Therefore, Degree 2 provides the better balance between model complexity and predictive performance.

### 7. Overfitting

Overfitting occurs when a model learns noise and unnecessary patterns from training data instead of the actual relationship.

Higher polynomial degrees can cause overfitting and reduce performance on unseen data.

### 8. Project Structure

CaseStudy65/
- dataset/
  - software_projects.csv
- notebook/
  - effort_estimator.ipynb
- model/
  - best_model.pkl
- generate_dataset.py
- app.py
- requirements.txt
- README.md

### 9. How to Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the dataset if required:

```bash
python generate_dataset.py
```

Launch the Streamlit application:

```bash
streamlit run app.py
```

The application accepts Function Points and Team Size and predicts software development effort in person-months.

### 10. Conclusion

The case study demonstrates how polynomial regression can model nonlinear relationships in software project effort estimation.

Degree 2 Polynomial Regression achieved the best test-set performance and was deployed through a Streamlit application with an interactive prediction and visualization interface.
