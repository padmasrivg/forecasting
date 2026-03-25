import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# 1. Load dataset
df = pd.read_csv("Superstore.csv", encoding='latin1')

# 2. Data Cleaning
df['Order Date'] = pd.to_datetime(df['Order Date'])
df = df.dropna()

# 3. Sort data
df = df.sort_values('Order Date')

# 4. Aggregate daily sales
daily_sales = df.groupby('Order Date')['Sales'].sum().reset_index()

# 5. Feature Engineering
daily_sales['Date_Ordinal'] = daily_sales['Order Date'].map(pd.Timestamp.toordinal)

# 6. Train-Test Split
train = daily_sales[:-30]
test = daily_sales[-30:]

X_train = train[['Date_Ordinal']]
y_train = train['Sales']

X_test = test[['Date_Ordinal']]
y_test = test['Sales']

# 7. Model Training
model = LinearRegression()
model.fit(X_train, y_train)

# 8. Prediction
predictions = model.predict(X_test)

# 9. Evaluation
mae = mean_absolute_error(y_test, predictions)
print("Mean Absolute Error:", mae)

# 10. Future Forecast (Next 30 Days)
future_dates = pd.date_range(start=daily_sales['Order Date'].max(), periods=30)
future_df = pd.DataFrame({'Order Date': future_dates})
future_df['Date_Ordinal'] = future_df['Order Date'].map(pd.Timestamp.toordinal)

future_predictions = model.predict(future_df[['Date_Ordinal']])

# 11. Visualization
plt.figure(figsize=(12,6))

plt.plot(daily_sales['Order Date'], daily_sales['Sales'], label='Actual Sales')
plt.plot(test['Order Date'], predictions, label='Predicted Sales')
plt.plot(future_df['Order Date'], future_predictions, label='Future Forecast', linestyle='dashed')

plt.xlabel("Date")
plt.ylabel("Sales")
plt.title("Sales Forecasting")
plt.legend()

plt.show()

plt.figure(figsize=(10,5))

monthly_sales = daily_sales.set_index('Order Date').resample('M').sum()

monthly_sales.plot(title="Monthly Sales Trend")

plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.show()