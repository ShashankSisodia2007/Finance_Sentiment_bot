import pandas as pd

# Sample data for your Finance Project
data = {
    'Company': ['Tesla', 'Apple', 'Reliance', 'Zomato', 'Microsoft', 'Google'],
    'Sector': ['Auto', 'Tech', 'Energy', 'Food-Tech', 'Tech', 'Tech'],
    'Current_Price': [240.50, 185.20, 2950.00, 150.10, 420.00, 145.00],
    'Target_Price': [280.00, 210.00, 3200.00, 180.00, 450.00, 160.00],
    'Market_Mood': ['Positive', 'Positive', 'Neutral', 'Negative', 'Positive', 'Neutral']
}

# DataFrame banana
df = pd.DataFrame(data)

# CSV file save karna
df.to_csv('company_data.csv', index=False)

print("✅ 'company_data.csv' successfully ban gayi hai aapke folder mein!")