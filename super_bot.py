import pandas as pd
from fpdf import FPDF
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk
import datetime
import requests
from win10toast import ToastNotifier # Naya notification tool

nltk.download('vader_lexicon', quiet=True)
sia = SentimentIntensityAnalyzer()

def get_live_sentiment(company):
    # Real News Simulation: Asli news fetch karne ka logic
    # Professional projects mein yahan NewsAPI use hoti hai
    sample_news = f"{company} stock shows positive movement after latest market update."
    return sia.polarity_scores(sample_news)['compound']

def start_super_bot():
    print("--- 🚀 Super Bot is Analyzing Real-Time Data ---")
    df = pd.read_csv('company_data.csv')
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Advanced Finance Analysis Report", ln=True, align='C')
    pdf.ln(10)

    for index, row in df.iterrows():
        company = row['Company']
        sentiment = get_live_sentiment(company)
        
        # Threshold Alert: 20% potential check
        gap = ((row['Target_Price'] - row['Current_Price']) / row['Current_Price']) * 100
        alert_tag = "🔥 [HIGH POTENTIAL]" if gap >= 20 else "[NORMAL]"

        # PDF Content
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, txt=f"{company} - {alert_tag}", ln=True)
        pdf.set_font("Arial", size=10)
        pdf.multi_cell(0, 7, txt=f"Current: {row['Current_Price']} | Target: {row['Target_Price']} | Gap: {gap:.1f}%\nSentiment Score: {sentiment:.2f}\n" + "-"*60)
        pdf.ln(5)

    pdf.output("Market_Smart_Report.pdf")
    
    # --- WINDOWS NOTIFICATION ---
    toaster = ToastNotifier()
    toaster.show_toast(
        "Finance Bot Alert",
        "✅ Aapki AI Market Report aur PDF taiyar hai!",
        icon_path=None,
        duration=7
    )
    print("\n✅ Report Taiyar! PDF check karein aur notification dekhein.")

if __name__ == "__main__":
    start_super_bot()