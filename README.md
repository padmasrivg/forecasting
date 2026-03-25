#  Sales Forecasting System using Machine Learning

##  Project Overview
This project focuses on predicting future sales using historical business data. Sales forecasting is an important task for businesses to make informed decisions related to inventory, staffing, and financial planning.

The model analyzes past sales trends and forecasts future demand, helping businesses prepare for upcoming changes.

---

##  Objective
- Predict future sales based on historical data
- Understand trends and patterns in sales
- Provide business insights for decision-making

---

##  Tools & Technologies Used
- Python
- Pandas
- Matplotlib
- Scikit-learn
- VS Code

---

##  Dataset
The dataset used is the **Superstore Sales Dataset**, which contains:
- Order Date
- Sales values
- Product and customer details

---

## ⚙️ Project Workflow

### 1. Data Cleaning
- Removed missing values
- Converted date column into proper format

### 2. Feature Engineering
- Converted dates into numerical format for model training

### 3. Model Building
- Used **Linear Regression** for forecasting sales

### 4. Model Evaluation
- Used **Mean Absolute Error (MAE)** to measure performance

### 5. Visualization
- Sales Forecast Graph (Actual vs Predicted vs Future)
- Monthly Sales Trend Graph

---

##  Results & Insights

- Sales data shows high fluctuations with occasional spikes
- The model captures the overall trend but not sudden spikes
- Monthly aggregation helps in understanding long-term trends
- Future forecast suggests relatively stable demand

---

##  Business Applications

-  Inventory Management → Helps maintain optimal stock levels  
-  Staff Planning → Allocate workforce efficiently  
-  Financial Planning → Estimate future revenue  
-  Decision Making → Supports business strategy  

---

##  Limitations

- Linear Regression cannot capture sudden spikes in sales
- Model accuracy can be improved using advanced techniques

---

##  Future Improvements

- Use advanced models like Random Forest or Time Series models
- Add seasonality and holiday effects
- Build an interactive dashboard (Streamlit / Power BI)

---

##  How to Run the Project

1. Clone or download the project
2. Install required libraries:
   ```bash
   pip install pandas matplotlib scikit-learn
