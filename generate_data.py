import pandas as pd
import random
from datetime import datetime,timedelta

descriptions = [
    "Starbucks", "Netflix", "Uber", "Walmart", "Shell gas", "Apple Music", "Mcdonalds", "Rent Payments", "Amazon", "Target"
]

data = []

for _ in range(50):
    date = datetime.now() - timedelta(days=random.randint(0,30))
    desc = random.choice(descriptions)
    amount = round(random.uniform(5.0, 150.0),2)

    if desc == "Rent Payment" : amount = 1200.00
    data.append([date.strftime("%Y-%m-%d"), desc, amount])
    
df = pd.DataFrame(data,columns=["Date", "Descriptions", "Amount"])
df.to_csv("test_expense.csv", index=False)

print("Success! Created 'test_expenses.csv' with 50 rows of data.")


