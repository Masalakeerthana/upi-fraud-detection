import os
import cv2
import pandas as pd
from pyzbar.pyzbar import decode

qr_folder = "../datasets/malicious"
data = []

for file in os.listdir(qr_folder):
    if file.endswith(".png"):
        img_path = os.path.join(qr_folder, file)
        img = cv2.imread(img_path)

        decoded_objects = decode(img)

        for obj in decoded_objects:
            url = obj.data.decode("utf-8")
            label = 1 if "malicious" in file.lower() else 0
            data.append([url, label])

df = pd.DataFrame(data, columns=["url", "label"])
df.to_csv("../datasets/qr_urls.csv", index=False)

print("✅ QR URLs extracted successfully and saved to qr_urls.csv")
