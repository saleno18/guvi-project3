import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://www.saucedemo.com"
PASSWORD = "secret_sauce"

class SauceDemoTest:
    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        self.wait = WebDriverWait(self.driver, 10)
        self.selected_products = []

    # ---------------------------
    # Utility Methods
    # ---------------------------
    def open_site(self):
        self.driver.get(BASE_URL)

    def wait_for(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def take_screenshot(self, name):
        self.driver.save_screenshot(name)
        print(f"Screenshot saved: {name}")

    # ---------------------------
    # Login Methods
    # ---------------------------
    def login(self, username, password):
        self.open_site()

        self.wait_for((By.ID, "user-name")).clear()
        self.driver.find_element(By.ID, "user-name").send_keys(kirthi@gmail.com)

        self.driver.find_element(By.ID, "password").clear()
        self.driver.find_element(By.ID, "password").send_keys(KirthiAj@123)

        self.driver.find_element(By.ID, "login-button").click()

    def is_logged_in(self):
        return "inventory.html" in self.driver.current_url

    # ---------------------------
    # TC1
    # ---------------------------
    def test_login_predefined_users(self):
        print("\nTC1: Login with predefined users")

        users = [
            "standard_user",
            "locked_out_user",
            "problem_user",
            "performance_glitch_user",
            "error_user",
            "visual_user"
        ]

        for user in users:
            try:
                self.login(user, PASSWORD)

                if user == "locked_out_user":
                    error = self.wait_for(
                        (By.CSS_SELECTOR, "[data-test='error']")
                    ).text
                    print(f"{user}: {error}")
                else:
                    if self.is_logged_in():
                        print(f"{user}: Login successful")
                        self.logout()
                    else:
                        print(f"{user}: Login failed")

            except Exception as e:
                print(f"{user}: Exception - {e}")

    # ---------------------------
    # TC2
    # ---------------------------
    def test_invalid_login(self):
        print("\nTC2: Invalid login")

        self.login("Kirthana@gmail.com", "Kirthi@123")

        error = self.wait_for(
            (By.CSS_SELECTOR, "[data-test='error']")
        ).text

        print(f"Error message: {error}")

    # ---------------------------
    # TC3
    # ---------------------------
    def logout(self):
        self.driver.find_element(By.ID, "react-burger-menu-btn").click()

        self.wait.until(
            EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
        ).click()

        print("Logged out successfully")

    def test_logout(self):
        print("\nTC3: Logout validation")

        self.login("standard_user", PASSWORD)
        self.logout()

        if "saucedemo.com" in self.driver.current_url:
            print("Logout successful")

    # ---------------------------
    # TC4
    # ---------------------------
    def test_cart_icon_visibility(self):
        print("\nTC4: Cart icon visibility")

        self.login("standard_user", PASSWORD)

        cart = self.wait_for(
            (By.CLASS_NAME, "shopping_cart_link")
        )

        print(f"Cart icon visible: {cart.is_displayed()}")

        self.logout()

    # ---------------------------
    # TC5
    # ---------------------------
    def select_random_products(self):
        products = self.driver.find_elements(By.CLASS_NAME, "inventory_item")

        indices = random.sample(range(len(products)), 4)

        self.selected_products = []

        print("\nTC5: Random product selection")

        for i in indices:
            products = self.driver.find_elements(By.CLASS_NAME, "inventory_item")
            item = products[i]

            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            price = item.find_element(By.CLASS_NAME, "inventory_item_price").text

            self.selected_products.append({
                "name": name,
                "price": price,
                "index": i
            })

            print(f"Selected: {name} - {price}")

    # ---------------------------
    # TC6
    # ---------------------------
    def add_selected_products_to_cart(self):
        print("\nTC6: Add selected products to cart")

        for product in self.selected_products:
            products = self.driver.find_elements(By.CLASS_NAME, "inventory_item")
            item = products[product["index"]]

            item.find_element(By.TAG_NAME, "button").click()
            print(f"Added: {product['name']}")

        badge = self.wait_for(
            (By.CLASS_NAME, "shopping_cart_badge")
        ).text

        print(f"Cart count: {badge}")

    # ---------------------------
    # TC7
    # ---------------------------
    def validate_cart_products(self):
        print("\nTC7: Validate cart products")

        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        cart_items = self.driver.find_elements(By.CLASS_NAME, "cart_item")

        cart_data = []

        for item in cart_items:
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            price = item.find_element(By.CLASS_NAME, "inventory_item_price").text

            cart_data.append({
                "name": name,
                "price": price
            })

            print(f"Cart Item: {name} - {price}")

        expected = sorted(
            [(p["name"], p["price"]) for p in self.selected_products]
        )

        actual = sorted(
            [(p["name"], p["price"]) for p in cart_data]
        )

        print(f"Cart validation: {expected == actual}")

    # ---------------------------
    # TC8
    # ---------------------------
    def checkout(self):
        print("\nTC8: Checkout process")

        self.driver.find_element(By.ID, "checkout").click()

        self.wait_for((By.ID, "first-name")).send_keys("kirthi")
        self.driver.find_element(By.ID, "last-name").send_keys("P")
        self.driver.find_element(By.ID, "postal-code").send_keys("600001")

        self.driver.find_element(By.ID, "continue").click()

        self.take_screenshot("order_summary.png")

        summary = self.wait_for(
            (By.CLASS_NAME, "summary_info")
        ).text

        print("Order Summary:")
        print(summary[:500])

        self.driver.find_element(By.ID, "finish").click()

        message = self.wait_for(
            (By.CLASS_NAME, "complete-header")
        ).text

        print(f"Confirmation: {message}")

    # ---------------------------
    # TC9
    # ---------------------------
    def validate_sorting(self):
        print("\nTC9: Sorting validation")

        self.driver.find_element(By.ID, "back-to-products").click()

        dropdown = Select(
            self.driver.find_element(By.CLASS_NAME, "product_sort_container")
        )

        # Price Low to High
        dropdown.select_by_visible_text("Price (low to high)")
        time.sleep(1)

        prices = [
            float(
                p.text.replace("$", "")
            )
            for p in self.driver.find_elements(
                By.CLASS_NAME, "inventory_item_price"
            )
        ]

        print(f"Low to High valid: {prices == sorted(prices)}")

        # Name Z to A
        dropdown.select_by_visible_text("Name (Z to A)")
        time.sleep(1)

        names = [
            n.text
            for n in self.driver.find_elements(
                By.CLASS_NAME, "inventory_item_name"
            )
        ]

        print(f"Z to A valid: {names == sorted(names, reverse=True)}")

    # ---------------------------
    # TC10
    # ---------------------------
    def reset_app_state(self):
        print("\nTC10: Reset App State")

        self.driver.find_element(By.ID, "react-burger-menu-btn").click()

        self.wait.until(
            EC.element_to_be_clickable((By.ID, "reset_sidebar_link"))
        ).click()

        time.sleep(1)

        badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")

        if len(badges) == 0:
            print("App state reset successful - cart cleared")
        else:
            print("Reset failed")

    # ---------------------------
    # Complete Flow
    # ---------------------------
    def run_all_tests(self):
        try:
            self.test_login_predefined_users()
            self.test_invalid_login()
            self.test_logout()
            self.test_cart_icon_visibility()

            print("\nStarting main purchase flow...")

            self.login("standard_user", PASSWORD)

            self.select_random_products()
            self.add_selected_products_to_cart()
            self.validate_cart_products()
            self.checkout()
            self.validate_sorting()
            self.reset_app_state()

            self.logout()

            print("\nAll test cases executed successfully.")

        except Exception as e:
            print(f"\nTest execution failed: {e}")
            self.take_screenshot("failure.png")

        finally:
            print("\nClosing browser...")
            self.driver.quit()

# ---------------------------
# Main Execution
# ---------------------------
if __name__ == "__main__":
    test = SauceDemoTest()
    test.run_all_tests()

