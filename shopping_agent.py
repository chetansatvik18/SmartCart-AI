import os
import pandas as pd
products = pd.read_csv("products.csv").to_dict(orient="records")
from groq import Groq

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

products = [
    {"name": "JBL Quantum 100", "category": "gaming headphones", "price": 3000},
    {"name": "Sony WH-CH520", "category": "wireless headphones", "price": 4500},
    {"name": "ASUS TUF Gaming F15", "category": "gaming laptop", "price": 70000},
    {"name": "MacBook Air M1", "category": "coding laptop", "price": 80000},
    {"name": "Logitech MX Master 3", "category": "productivity mouse", "price": 9000},
]

print("\n🤖 SmartCart AI – Shopping Recommendation Agent")
print("--------------------------------------")

user_query = input("\n👉 Enter your shopping request: ")
# Simple budget extraction
import re

budget_match = re.search(r"\d+", user_query)
if budget_match:
    budget = int(budget_match.group())
    filtered_products = [p for p in products if p["price"] <= budget]
else:
    filtered_products = products

prompt = f"""
You are an intelligent shopping assistant.

User request:
{user_query}

Available products:
{filtered_products}

Recommend the best matching products and explain briefly.
"""

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{"role": "user", "content": prompt}]
)

print("\n✅ AI Recommendations:\n")
print(response.choices[0].message.content)