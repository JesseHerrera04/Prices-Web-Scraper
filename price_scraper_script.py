import requests
from bs4 import BeautifulSoup as bs

# Fetch the webpage content in HTML format via HTTP GET Request
# For demonstration purposes, mock data will be used instead of an actual HTTP request to a live website.
# response = requests.get("https://www.fakemarketplace.com/item123")
# raw_html = response.text

mock_html = """
<div class="listing-card">
    <h1 class="item-title">Vintage Coach Chronograph Watch</h1>
    <span class="seller-rating">4.8 stars</span>
    <div class="pricing-box">
        <span class="actual-item-price">$125.00</span>
        <span class="shipping-cost">+$5.99 Shipping</span>
    </div>
    <div class="inventory-status">1 left in stock!</div>
</div>        
"""


# Parse the raw/mock html using BeautifulSoup
soup = bs(mock_html, 'html.parser')

# Search for the target elements in the raw HTML (in this case, watch price) 
target_price = soup.find("span", class_="actual-item-price")
target_name = soup.find("h1", class_="item-title")

# Extract the text from the target element, and check if it exists before trying to access it
if target_price and target_name:
    price_text = target_price.text
    name_text = target_name.text
    print(f"Item name: {name_text} | Price: {price_text}")
else:
    print("Item information not found or incomplete...")    
