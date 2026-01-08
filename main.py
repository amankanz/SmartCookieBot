from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import TimeoutException
import time
import re
from selenium.common.exceptions import StaleElementReferenceException, ElementClickInterceptedException



# Keep browser open after program finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")

wait = WebDriverWait(driver, 15)
big_cookie = wait.until(EC.element_to_be_clickable((By.ID, "bigCookie")))



GAME_DURATION = 5 * 60  # 5 minutes
start_time = time.time()

try:
    english = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "langSelect-EN"))
    )
    english.click()
    print("Language set to English")
except TimeoutException:
    print("Language already selected")

def get_price(product_index):
    try:
        text = driver.find_element(By.ID, f"productPrice{product_index}").text
        return int(text.replace(",", "")) if text else None
    except StaleElementReferenceException:
        return None

def buy_product(index, name, cookies):
    price = get_price(index)
    if price and cookies >= price:
        try:
            product = driver.find_element(By.ID, f"product{index}")
            driver.execute_script("arguments[0].click();", product)
            print(f"Bought {name}")
        except (StaleElementReferenceException, ElementClickInterceptedException):
            pass


def hire_grandma(cookies):
    try:
        price = int(driver.find_element(By.ID, "productPrice1").text)
        if cookies >= price:
            driver.find_element(By.ID, "product1").click()
            print("Grandma hired!")
    except StaleElementReferenceException:
        pass


def buy_cursor(cookies):
    try:
        price = int(driver.find_element(By.ID, "productPrice0").text)
        if cookies >= price:
            driver.find_element(By.ID, "product0").click()
            print("Cursor bought!")
    except StaleElementReferenceException:
        pass

def get_cookies_count():
    try:
        text = driver.find_element(By.ID, "cookies").text
        match = re.search(r"\d+", text.replace(",", ""))
        return int(match.group()) if match else 0
    except StaleElementReferenceException:
        return 0

last_buy = time.time()


def click_cookie():
    try:
        driver.execute_script(
            "document.getElementById('bigCookie').click();"
        )
    except:
        pass

def close_cookie_banner():
    try:
        driver.execute_script("""
            const banner = document.querySelector('.cc_container');
            if (banner) banner.remove();
        """)
        print("Cookie banner removed")
    except:
        pass

close_cookie_banner()


while True:
    # Stop after 5 minutes
    if time.time() - start_time >= GAME_DURATION:
        break

    big_cookie = driver.find_element(By.ID, "bigCookie")

    # My cookies
    cookies = get_cookies_count()

    prices = {
        "cursor": get_price(0),
        "grandma": get_price(1),
        "farm": get_price(2),
    }

    items = {k: v for k, v in prices.items() if v is not None}
    affordable = {k: v for k, v in items.items() if cookies >= v}

    def buy_product(index, name, cookies):
        price = get_price(index)
        if price and cookies >= price:
            try:
                driver.find_element(By.ID, f"product{index}").click()
                print(f"Bought {name}")
            except StaleElementReferenceException:
                pass


    now = time.time()
    if now - last_buy >= 5:
        # evaluate best purchase
        if affordable:
            best = max(affordable, key=affordable.get)
            if best == "farm":
                buy_product(2, "Farm", cookies)
            elif best == "grandma":
                buy_product(1, "Grandma", cookies)
            elif best == "cursor":
                buy_product(0, "Cursor", cookies)

        last_buy = now

    click_cookie()
    time.sleep(0.01)

# After 5 minutes of Game playing
try:
    cookies_element = driver.find_element(By.ID, "cookies")
    print(f"\n Final result after 5 minutes: {cookies_element.text}")

    # Quit program
    driver.quit()
except:
    print("Couldn't final cookie count")







# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.common.exceptions import NoSuchElementException
# from time import sleep, time
#
# # Setup Chrome driver
# chrome_options = webdriver.ChromeOptions()
# chrome_options.add_experimental_option("detach", True)
# driver = webdriver.Chrome(options=chrome_options)
#
# driver.get("https://ozh.github.io/cookieclicker/")
#
# # Wait for page to load just in case
# sleep(3)
#
# # Handle initial popups (cookies consent does not have to be clicked, but language does)
# print("Looking for language selection...")
# try:
#     # Select English language
#     language_button = driver.find_element(by=By.ID, value="langSelect-EN")
#     print("Found language button, clicking...")
#     language_button.click()
#     sleep(3) # more loading
# except NoSuchElementException:
#     print("Language selection not found")
#
# # Wait for everything to settle
# sleep(2)
#
# # Find the big cookie to click
# cookie = driver.find_element(by=By.ID, value="bigCookie")
#
# # Get all store items (products 0-17)
# item_ids = [f"product{i}" for i in range(18)]
#
# # Set timers
# wait_time = 5
# timeout = time() + wait_time  # Check for purchases every 5 seconds
# five_min = time() + 60 * 5  # Run for 5 minutes
#
# while True:
#     cookie.click()
#
#     # Every 5 seconds, try to buy the most expensive item we can afford
#     if time() > timeout:
#         try:
#             # Get current cookie count
#             cookies_element = driver.find_element(by=By.ID, value="cookies")
#             cookie_text = cookies_element.text
#             # Extract number from text like "123 cookies"
#             cookie_count = int(cookie_text.split()[0].replace(",", ""))
#
#             # Find all available products in the store
#             products = driver.find_elements(by=By.CSS_SELECTOR, value="div[id^='product']")
#
#             # Find the most expensive item we can afford
#             best_item = None
#             for product in reversed(products):  # Start from most expensive (bottom of list)
#                 # Check if item is available and affordable (enabled class)
#                 if "enabled" in product.get_attribute("class"):
#                     best_item = product
#                     break
#
#             # Buy the best item if found
#             if best_item:
#                 best_item.click()
#                 print(f"Bought item: {best_item.get_attribute('id')}")
#
#         except (NoSuchElementException, ValueError):
#             print("Couldn't find cookie count or items")
#
#         # Reset timer
#         timeout = time() + wait_time
#
#     # Stop after 5 minutes
#     if time() > five_min:
#         try:
#             cookies_element = driver.find_element(by=By.ID, value="cookies")
#             print(f"Final result: {cookies_element.text}")
#         except NoSuchElementException:
#             print("Couldn't get final cookie count")
#         break