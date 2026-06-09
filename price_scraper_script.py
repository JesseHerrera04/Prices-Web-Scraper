import requests
from bs4 import BeautifulSoup as bs

# First, set header information to mimic a real browser request (optional but can help avoid being blocked by the website)
custom_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# Fetch the webpage content in HTML format via HTTP GET Request
# Use headers=custom_headers to include the custom headers in the request
# Note: The URL used here is just an example and may not correspond to an actual listing. You may need to update it to a valid eBay listing for testing.
response = requests.get("https://www.ebay.com/b/Coach-Wristwatches-with-Chronograph/31387/bn_7113489439", headers=custom_headers)
raw_html = response.text

# mock_html = """
# <div class="listing-card">
#     <h1 class="item-title">Vintage Coach Chronograph Watch</h1>
#     <span class="seller-rating">4.8 stars</span>
#     <div class="pricing-box">
#         <span class="actual-item-price">$125.00</span>
#         <span class="shipping-cost">+$5.99 Shipping</span>
#     </div>
#     <div class="inventory-status">1 left in stock!</div>
# </div>        
# """


# Parse the raw/mock html using BeautifulSoup
soup = bs(raw_html, 'html.parser')

# Search for the target elements in the raw HTML (in this case, watch price) 
target_price = soup.find("span", class_="textual-display bsig__price bsig__price--displayprice")
target_name = soup.find("h3", class_="textual-display bsig__title__text")

# Extract the text from the target element, and check if it exists before trying to access it
if target_price and target_name:
    # Clean the incoming text if necessary
    price_text = target_price.text.replace("$", "").strip()  # Remove the dollar sign and any leading/trailing whitespace
    name_text = target_name.text.strip()  # Remove leading/trailing whitespace

    # Cast the price as a float and compare it to a threshold value (e.g. $100.00)
    price_value = float(price_text)
    threshold_value = 150.00

    print(f"Item name: {name_text} | Price: {price_text}")
    # Check threshold and print out alert if item is below threshold
    if price_value < threshold_value:
        print(f"ALERT: The price is below the threshold of ${threshold_value}, consider purchasing!")
else:
    print("Item information not found or incomplete...")    
