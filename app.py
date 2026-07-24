import time
import streamlit as st

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager


# -------------------------------
# Streamlit Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Price Comparison",
    page_icon="🛒"
)

st.title("🛒 Product Price Comparison Using Selenium")


# -------------------------------
# Input Product Name
# -------------------------------

keyword = st.text_input(
    "Enter Product Name",
    placeholder="Example: iPhone 16"
)


# Store prices
prices = {}


# -------------------------------
# Website URLs
# -------------------------------

def get_urls(product):

    search = product.replace(" ", "+")

    urls = {

        "Amazon":
        f"https://www.amazon.in/s?k={search}",


        "Ajio":
        f"https://www.ajio.com/search/?text={search}"

    }

    return urls



# -------------------------------
# Start Selenium Driver
# -------------------------------

def start_driver():

    options = webdriver.ChromeOptions()

    # Run Chrome without opening window
    options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")

    options.add_argument("--disable-dev-shm-usage")

    options.add_argument(
        "--disable-blink-features=AutomationControlled"
    )


    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )


    return driver




# -------------------------------
# Scrape Prices
# -------------------------------

def scrape(url, platform_name):

    driver = None


    try:

        st.write(
            f"🔍 Searching {platform_name}..."
        )


        driver = start_driver()


        driver.get(url)


        # wait for page loading

        time.sleep(5)



        if platform_name == "Amazon":


            products = driver.find_elements(
                By.CSS_SELECTOR,
                "span.a-price-whole"
            )



        elif platform_name == "Ajio":


            products = driver.find_elements(
                By.CSS_SELECTOR,
                "span.price"
            )


        else:

            products = []



        if products:


            price = products[0].text

            price = price.replace(",", "")


            prices[platform_name] = price


            st.success(
                f"{platform_name} price found: ₹{price}"
            )


        else:


            st.warning(
                f"No price found on {platform_name}"
            )



    except Exception as e:


        st.error(
            f"{platform_name} Error: {e}"
        )



    finally:


        if driver:


            driver.quit()





# -------------------------------
# Display Comparison
# -------------------------------

def priceComparison():


    st.subheader(
        "📊 Price Comparison Result"
    )


    if prices:


        lowest = min(
            prices.values()
        )


        for site, price in prices.items():


            if price == lowest:

                st.success(
                    f"🏆 {site}: ₹{price} (Lowest Price)"
                )


            else:

                st.write(
                    f"{site}: ₹{price}"
                )



    else:


        st.info(
            "No price data available"
        )





# -------------------------------
# Main Execution
# -------------------------------

if st.button("Compare Prices"):


    if keyword:


        websites = get_urls(keyword)


        for site, link in websites.items():


            scrape(
                link,
                site
            )


        priceComparison()



    else:


        st.warning(
            "Please enter a product name"
        )