import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('company_data.csv')

# Graph: Current vs Target Price ka comparison
df.plot(x='Company', y=['Current_Price', 'Target_Price'], kind='bar', figsize=(10,5))
plt.title('Stock Price Potential Analysis')
plt.ylabel('Price')
plt.grid(axis='y', alpha=0.3)

# Report auto-save karna
plt.savefig('market_analysis_chart.png')
print("📈 Automated chart 'market_analysis_chart.png' save ho gaya hai!")
plt.show()