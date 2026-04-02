import csv
import random
from datetime import datetime, timedelta

rows = []
start_date = datetime(2025, 1, 1)

for i in range(1, 2001):
    participant_id = f"P{i:04d}"
    age = random.randint(20, 40)
    gender = random.choice(["M", "F"])
    group = "control" if i % 2 == 0 else "experimental"
    condition = random.choice(["baseline", "stimulus_A", "stimulus_B"])
    
    if group == "control":
        reaction_time = random.randint(480, 550)
        accuracy = round(random.uniform(0.90, 0.97), 2)
        stress = random.randint(2, 4)
    else:
        reaction_time = random.randint(600, 720)
        accuracy = round(random.uniform(0.75, 0.85), 2)
        stress = random.randint(5, 8)
    
    date = (start_date + timedelta(days=i % 30)).strftime("%Y-%m-%d")
    
    rows.append([
        participant_id, age, gender, group,
        condition, reaction_time, accuracy,
        stress, date
    ])

with open("neuro_dataset_2000.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "participant_id","age","gender","group",
        "condition","reaction_time_ms","accuracy",
        "stress_level","session_date"
    ])
    writer.writerows(rows)

print("CSV file created: neuro_dataset_2000.csv")