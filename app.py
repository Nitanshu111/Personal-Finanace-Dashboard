import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def categorize_expense(desc):
    desc = desc.lower()
    if any(word in desc for word in ['starbucks', 'mcdonalds']):
        return "Food & Drink"
    
    if any(word in desc for word in ['uber', 'shell']):
        return "Transport"
    
    if any(word in desc for word in ['netflix', 'apple']):
        return "Subscription"
    
    if any(word in desc for word in ['walmart', 'amazon', 'target']):
        return "Shopping"
    
    if 'rent' in desc: 
        return "Rent/Housing"
    return "Other"

def get_summary(df):
    summary = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
    return summary

try:
    data = load_data('test_expense.csv')

    data['Category'] = data['Descriptions'].apply(categorize_expense)

    total_spent = data['Amount'].sum()
    category_totals = get_summary(data)

    print("---FINANCE REPORT---")
    print(f"Total Spent this month: ${total_spent:.2f}")
    print("\nSpening by Category:")
    print(category_totals)

    most_expensive = data.loc[data['Amount'].idmax()]
    print(f"\nLargest Purchase:{most_expensive['Description']} for ${most_expensive['Amount']}")

except FileNotFoundError:
    print("Error: 'test_expense.csv' not found. Run your generator script first! ")