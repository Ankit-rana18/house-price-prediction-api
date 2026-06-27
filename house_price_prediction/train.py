from sklearn.model_selection import train_test_split
from sklearn.datasets import fetch_california_housing
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor 
import pandas as pd
import joblib

data=fetch_california_housing()

X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target    

X_train, X_test, y_train, y_test = train_test_split(X, y, 
                                                    test_size=0.2, 
                                                    random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
mae = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error: ${mae *100000:.2f}")
print(f"R-squared: {r2:.2f}")

joblib.dump(model, 'house_price_model.joblib')
joblib.dump(X.columns, 'house_columns.joblib')