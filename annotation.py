import pandas as pd
data = pd.read_csv("labels.csv")
total = len(data)
correct = 0
for index, row in data.iterrows():
    if row["expected_label"] == row["ai_predicted_label"]:
        correct += 1
    else:
        print(f"Mismatch found in {row['image_name']}")
accuracy = (correct / total) * 100
print(f"AI Label Accuracy: {accuracy}%")