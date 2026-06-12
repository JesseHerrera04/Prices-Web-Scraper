import requests
from bs4 import BeautifulSoup as bs
import time
import random

'''
This function performs a scrape of a single ebay page and returns product data 
'''
def webpage_scrape(url: str, custom_headers: dict, price_threshold: float):
    # Fetch the webpage content in HTML format via HTTP GET Request
    # Use headers=custom_headers to include the custom headers in the request
    # Note: The URL used here is just an example and may not correspond to an actual listing. You may need to update it to a valid eBay listing for testing.
    response = requests.get(url, headers=custom_headers)
    raw_html = response.text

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

            # Check threshold and print out alert if item is below threshold
            if price_value < price_threshold:
                print(f"ALERT: Item: {name_text} | The price of: ${price_value}; is below the threshold of ${price_threshold}, consider purchasing!") 
                # Print separator line
                print("------------------------------------------------------------------------------------------------------\n")    
 


if __name__ == "__main__":
    # Scrape multiple pages of ebay listings
    # Get user input for number of pages to scrape
    while True:
        page_nums = input("Enter Number of Pages to Scrape: ")
        if page_nums.isdigit():
            page_nums = int(page_nums)
            break
        else:
            print("Invalid input. Please enter a positive integer.")



    # Set the url for the products
    url = "https://www.ebay.com/b/Coach-Wristwatches-with-Chronograph/31387/bn_7113489439"

    # Set the headers to be able to bypass site security
    custom_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    # Loop through each page in the specified range
    for page_num in range(1, page_nums + 1):
        print("###########################################################################################\n")
        print(f"Now scraping page: {page_num}\n\n")
        if page_num > 1:
            webpage_scrape(f"{url}?_pgn={page_num}&rt=nc", custom_headers, 100.00)
        else:
            webpage_scrape(f"{url}", custom_headers, 100.00)

        # Wait a few seconds to prevent 429 error or accidental server overload
        print("Cooldown, please wait...\n")
        time.sleep(random.uniform(3,8))

    print("\n\nScraping completed. Goodbye! :)")        

