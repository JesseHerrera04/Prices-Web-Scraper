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

# Get the parent element that holds the information we want to extract (in this case, the listing card)
listing_cards = soup.find_all("li", class_="brwrvr__item-card")

if not listing_cards:
    print("ERROR: No listings detected. Please check URL or headers and try again later.")
    exit() # No point in executing the program with broken or no data, so exit.

# Loop through the listing cards and extract the price and name for each item
for card in listing_cards:

    # Search for the target elements in the raw HTML, do validation checks first 
    target_name = card.find("h3", class_="textual-display bsig__title__text")

    # Check if actually a product (should have title). Skip otherwise
    if not target_name:
        continue
    
    # Extract price if IS a product
    target_price = card.find("span", class_="textual-display bsig__price bsig__price--displayprice")

    # Extract the text from the target element, and check if it has all required data
    if not target_price:
        print(f"ERROR: Found Item: {target_name.text.strip()}; but no price is available. Please check class names and try again later.")
    else:
        # Clean the incoming text if necessary
        # Get the first price (lowest), remove the dollar sign, hyphen, commas, and any leading/trailing whitespace
        price_text = target_price.text.replace("to", "-").split("-")[0].replace("$", "").replace(",", "").strip()
        name_text = target_name.text.strip()  # Remove leading/trailing whitespace

        # Cast the price as a float and compare it to a threshold value (e.g. $100.00)
        price_value = float(price_text)
        threshold_value = 150.00

        # Check threshold and print out alert if item is below threshold
        if price_value < threshold_value:
            print(f"ALERT: Item: {name_text} | The price of: ${price_value}; is below the threshold of ${threshold_value}, consider purchasing!\n")  
