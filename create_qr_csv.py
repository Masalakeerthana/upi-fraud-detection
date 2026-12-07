import os
import pandas as pd

base_path = "../datasets"
data = []

# Malicious QR folder
malicious_path = os.path.join(base_path, "malicious")
if os.path.exists(malicious_path):
    for file in os.listdir(malicious_path):
        if file.endswith(".png"):
            # Use filename as identifier
            data.append([file, 1])  # 1 = malicious

# Benign QR folder (if exists)
benign_path = os.path.join(base_path, "benign")
if os.path.exists(benign_path):
    for file in os.listdir(benign_path):
        if file.endswith(".png"):
            data.append([file, 0])  # 0 = benign

# Create CSV
df = pd.DataFrame(data, columns=["qr_id", "label"])
df.to_csv("../datasets/qr_labels.csv", index=False)

print("✅ qr_labels.csv created successfully")

