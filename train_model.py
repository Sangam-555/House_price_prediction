import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pickle
# Load dataset
data = pd.read_csv("dataset/price_paid_records.csv")
# Take sample (1000 rows)
data_sample = data.sample(1000, random_state=42)
# Save sample as new CSV
data_sample.to_csv("dataset/price_paid_records_sample.csv", index=False)
# Check data
print(data_sample.head())
print(data_sample.columns)
print(data_sample.info())
# Convert Date of Transfer to datetime
data_sample["date"] = pd.to_datetime(data_sample["Date of Transfer"])
# Convert datetime to numeric
data_sample["date_ordinal"] = data_sample["date"].map(lambda x: x.toordinal())
# Separate X and y
X = data_sample[["date_ordinal"]]
y = data_sample["Price"]
# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
# Choose model
model = LinearRegression()
# Train model
model.fit(X_train, y_train)
# Predict
y_pred = model.predict(X_test)
print("Sample predictions:", y_pred[:5])
# save model 
with open("model/house_price.pkl","wb") as f:
    pickle.dump(model,f)

