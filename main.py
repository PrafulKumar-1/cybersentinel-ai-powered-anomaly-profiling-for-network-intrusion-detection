import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix

# Generate synthetic network traffic data
np.random.seed(42)
n_samples = 300
normal_data = pd.DataFrame({
    'duration': np.random.normal(10, 2, n_samples),
    'src_bytes': np.random.normal(1000, 200, n_samples),
    'dst_bytes': np.random.normal(1000, 200, n_samples),
    'packet_count': np.random.normal(50, 10, n_samples)
})

# Introduce anomalies
n_anomalies = 50
anomalous_data = pd.DataFrame({
    'duration': np.random.uniform(50, 100, n_anomalies),
    'src_bytes': np.random.uniform(5000, 10000, n_anomalies),
    'dst_bytes': np.random.uniform(5000, 10000, n_anomalies),
    'packet_count': np.random.uniform(200, 300, n_anomalies)
})

# Combine normal and anomalous data
data = pd.concat([normal_data, anomalous_data], ignore_index=True)
data['label'] = [0] * n_samples + [1] * n_anomalies  # 0: normal, 1: anomaly

# Split data into training and testing sets
X = data[['duration', 'src_bytes', 'dst_bytes', 'packet_count']]
y = data['label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train the Isolation Forest model
model = IsolationForest(n_estimators=100, contamination=float(n_anomalies) / (n_samples + n_anomalies), random_state=42)
model.fit(X_train)

# Make predictions on the test set
y_pred = model.predict(X_test)
y_pred[y_pred == 1] = 0  # Normal
y_pred[y_pred == -1] = 1 # Anomaly

# Evaluate the model
print("Classification Report:")
print(classification_report(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Visualize the results (optional)
plt.figure(figsize=(8, 6))
plt.scatter(X_test['src_bytes'], X_test['dst_bytes'], c=y_pred, cmap='viridis')
plt.title('Anomaly Detection Results')
plt.xlabel('Source Bytes')
plt.ylabel('Destination Bytes')
plt.colorbar(label='Anomaly (1) / Normal (0)')
plt.show()