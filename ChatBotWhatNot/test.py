from argparse import Action
from selenium import webdriver
import pyperclip
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
from threading import Thread
import random
from threading import Lock



options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Run Chrome in headless mode
options.add_argument("--no-sandbox")  # Bypass OS security model
options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems
options.add_argument("--remote-debugging-port=9222")  # Enable remote debugging
options.add_argument("--disable-gpu")  # Disable GPU (required for headless mode)
options.add_argument(f"--user-data-dir=/home/gmusnap22/chrome-profile")  # Profile directory
options.add_argument(f"--profile-directory=Profile 8")  # Use specific profile


driver = webdriver.Chrome(options=options)

driver.get("https://www.whatnot.com/login")

# Wait for the page to load
driver.implicitly_wait(10)


# Find and click the "Continue with Google" button by its class name
email_button = driver.find_element(By.CLASS_NAME, "dXrr4")
email_button.click()
driver.implicitly_wait(10)

# Input the Google email
#email_input = driver.find_element(By.ID, "identifierId")
#email_input.send_keys("michald317@gmail.com")  # Replace with your actual email

#driver.implicitly_wait(10)

#actions = ActionChains(driver)
#actions.send_keys(Keys.TAB * 4)
#actions.send_keys(Keys.ENTER)
#actions.perform()

#driver.implicitly_wait(10)

# Input the password email
#email_input = driver.find_element(By.NAME, "Passwd")
#email_input.send_keys("password here")  # Replace with your actual passs
#driver.implicitly_wait(10)

actions = ActionChains(driver)
actions.send_keys(Keys.TAB * 2)
actions.send_keys(Keys.ENTER)
actions.perform()

# Delay in seconds
time.sleep(5)

driver.get("https://www.whatnot.com/user/00bellabandzzz/shows")


#Locate the div with data-key="livestream0" and find the parent <a> tag
try:
    # Locate the div with the appropriate class
    current_stream = driver.find_element(By.CSS_SELECTOR, 
        'div.absolute.inset-0.bg-gradient-to-b.from-black\\/60.from-0\\%.via-black\\/0.via-30\\%'
    )

    # Check if a parent element with an <a> tag exists
    parent_a_tag = current_stream.find_element(By.XPATH, './ancestor::a')
    
    # Ensure the href is properly formatted and construct the full URL
    base_url = "https://www.whatnot.com"
    href = parent_a_tag.get_attribute('href')

    # Check if the href already contains the base URL or is a relative path
    if not href.startswith("http"):
        full_url = f"{base_url}{href}"
    else:
        full_url = href

    # Navigate to the constructed URL
    driver.get(full_url)
    print(f"Navigated to: {full_url}")

except NoSuchElementException as e:
    print("Failed to locate the current stream div or parent <a> tag:", e)



# Create a global lock
chat_lock = Lock()

# Allow time for the page to load and the dynamic content to update
time.sleep(5)

def get_viewer_count():
    css_selector = "div[style='opacity: 1; display: inline; transition: 0.8s cubic-bezier(0.16, 1, 0.3, 1);']"
    try:
        element = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, css_selector)))
        number_text = element.text
        return int(number_text)
    except Exception as e:
        print(f'Failed to find element: {e}')

        return 0
    


def send_messages():
    emoji_message = "Let's goo chat ❗🔥"
    support_message = " 💬 If there’s any issue with your order, don’t hesitate to DM us. Our team will make sure you have an amazing experience! 💬"
    messages = [emoji_message, support_message]
    
    while True:
        viewer_count = get_viewer_count()

        if 0 <= viewer_count <= 20:
            sleep_duration = 135
        elif 21 <= viewer_count <= 30:
            sleep_duration = 125
        elif 31 <= viewer_count <= 50:
            sleep_duration = 85
        else:
            sleep_duration = 75
        
        try:
            chat_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-cy="chat_text_field"]'))
            )

            # Wait until the chat input field is clear
            while chat_input.get_attribute('value') != "":
                print("Chat input is not clear, waiting for it to clear...")
                time.sleep(1)

            # Randomly select one message to send
            message = random.choice(messages)

            # Use JavaScript `execCommand` to insert the message
            driver.execute_script("""
                var input = arguments[0];
                var text = arguments[1];
                input.focus();
                document.execCommand('insertText', false, text);
            """, chat_input, message)

            # Send the message by pressing ENTER
            chat_input.send_keys(Keys.ENTER)

            print(f'Sent message: "{message}" with {viewer_count} viewers. Sleeping for {sleep_duration} seconds.')
        
        except Exception as e:
            print(f'Failed to send message: {e}')

        # Sleep for the determined interval before sending the next message
        time.sleep(sleep_duration)
        

def announcements():
    # List of announcements
    time.sleep(6)
    announcements_list = [
        " 🌟 Welcome to 00BellaBandzzz! 🌟\n\n🎉 Get ready to snag incredible items in just seconds! 🕒",
        " 💥 Fast-paced, thrilling auctions that keep you on the edge of your seat! 💥",
        " 💎 Exclusive items up for grabs – don’t miss out! 💎",
        " ✅📦 Everything sold on this stream is BRAND NEW! 📦✅",
        " 🚀 We strive for next day shipping! 🚀",
        " 🎁 Amazing giveaways throughout the stream – stay tuned! 🎁",
        " 🔥 Special deals and surprises you won’t find anywhere else! 🔥",
        " 📱 Join us now and be part of the excitement! 📱",
        " 🔔 Hit that follow button to never miss a live show! 🔔",
        
    ]

    while True:
        viewer_count = get_viewer_count()

        if 0 <= viewer_count <= 20:
            sleep_duration = 120
        elif 21 <= viewer_count <= 30:
            sleep_duration = 95
        else:
            sleep_duration = 95

        announcement_message = random.choice(announcements_list)

        # Acquire the lock before sending the message
        with chat_lock:
            try:
                chat_input = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-cy="chat_text_field"]'))
                )
                chat_input.clear()
                chat_input.send_keys("/announce")

                driver.execute_script("""
                    var input = arguments[0];
                    var text = arguments[1];
                    input.focus();
                    document.execCommand('insertText', false, text);
                """, chat_input, announcement_message)

                chat_input.send_keys(Keys.ENTER)
                print(f'Sent announcement: "{announcement_message}" with {viewer_count} viewers.')

            except Exception as e:
                print(f'Failed to send announcement: {e}')
        
        time.sleep(sleep_duration)
        

def is_skull_visible():
    try:
        # Use JavaScript to check if the skull SVG exists in the DOM
        skull_exists = driver.execute_script("""
            return document.querySelector("svg[data-icon='skull']") !== null;
        """)
        return skull_exists
    except Exception as e:
        print(f"Error checking skull visibility: {e}")
        return False

def monitor_hidden_div():
    last_message = ""
    first_purchase_flag = False

    while True:
        if is_skull_visible():
            print("Skull is visible. Monitoring for messages...")
            try:
                # Locate the specific div with the given style attributes
                message_div = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located(
                        (By.XPATH, "//div[contains(@style, 'display: flex; flex-direction: column; align-items: start; justify-content: center;')]/div[@style='font-size: 14px; font-weight: bold;']")
                    )
                )
                
                alert_emoji = "🚨"
                exclamation_fire = "❗🔥"
                diamond_emoji = "💎"
                
                # Extract the text content
                message = message_div.text.strip()
                
                # Check if the message has changed
                if message and message != last_message:
                    last_message = message
                    nick = message.split()[0]  # Assume the nickname is the first word in the message
                    
                    # Send SNIPERRR message
                    chat_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-cy="chat_text_field"]')))
                    chat_input.clear()
                    chat_input.send_keys(f"@{nick} ")
                    chat_input.send_keys(Keys.BACKSPACE)
                    time.sleep(1)
                    chat_input.send_keys(Keys.ENTER)
                    pyperclip.copy(alert_emoji)
                    chat_input.send_keys(Keys.CONTROL, 'v')
                    chat_input.send_keys(f" SNIPERRR!")
                    pyperclip.copy(exclamation_fire)
                    chat_input.send_keys(Keys.CONTROL, 'v')
                    chat_input.send_keys(Keys.ENTER)
                    print(f"Sent message: '{nick} is a SNIPERRRR!'")
                    

            except TimeoutException:
                print("No message div found within the time limit.")
            except Exception as e:
                print(f"Error monitoring messages: {e}")
        
        else:
            print("Skull not visible. Checking again in 1 second.")
        
        time.sleep(1)  # Wait before checking again

        
def greet_new_users():
    last_greeted = set()
    viewer_count = get_viewer_count()
    time.sleep(3)

    while viewer_count < 50:
        try:
            message_divs = driver.find_elements(By.CSS_SELECTOR, "div[style*='padding: 0px 10px; text-shadow: rgba(0, 0, 0, 0.5) 1px 1px 2px;']")
            new_users = []

            for message_div in message_divs:
                nickname_div = message_div.find_element(By.CSS_SELECTOR, "div[style*='font-weight: 600; cursor: pointer; display: flex; align-items: center;']")
                message_text_div = message_div.find_element(By.CSS_SELECTOR, "div[style*='display: inline; overflow-wrap: break-word; text-overflow: ellipsis;']")
                nickname = nickname_div.text.strip()
                message_text = message_text_div.text.strip()

                if "joined" in message_text.lower() and nickname not in last_greeted:
                    new_users.append(nickname)

            if new_users:
                newest_user = new_users[-1]
                welcome_message = f"👋😄 Welcome @{newest_user}!"

                with chat_lock:
                    try:
                        chat_input = WebDriverWait(driver, 10).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[data-cy="chat_text_field"]'))
                        )

                        while chat_input.get_attribute('value') != "":
                            print("Chat input is not clear, waiting for it to clear...")
                            time.sleep(1)

                        chat_input.clear()

                        driver.execute_script("""
                            var input = arguments[0];
                            var text = arguments[1];
                            input.focus();
                            document.execCommand('insertText', false, text);
                        """, chat_input, welcome_message)

                        chat_input.send_keys(Keys.BACKSPACE)
                        time.sleep(1)
                        chat_input.send_keys(Keys.ENTER)
                        chat_input.send_keys(Keys.ENTER)

                        print(f'Greeted {newest_user} with message: "{welcome_message}"')
                        last_greeted.add(newest_user)

                    except Exception as e:
                        print(f"Error in greeting new users: {e}")

            time.sleep(30)

        except Exception as e:
            print(f"Error in greeting new users: {e}")

        time.sleep(1)


def check_page_change():
    initial_url = driver.current_url
    while True:
        time.sleep(1)
        if driver.current_url != initial_url:
            print("Page URL changed. Shutting down the bot.")
            driver.quit()
            break


page_change_thread = Thread(target=check_page_change)
page_change_thread.start()

# Start the greeting function in a separate thread
greeting_thread = Thread(target=greet_new_users)
greeting_thread.start()

#Your existing threads for sending messages
message_thread = Thread(target=send_messages)
message_thread.start()

is_skull_visible_thread = Thread(target=is_skull_visible)
is_skull_visible_thread.start()

monitor_hidden_thread = Thread(target=monitor_hidden_div)
monitor_hidden_thread.start()

announcement_thread = Thread(target=announcements)
announcement_thread.start()

def close_browser_after_delay():
    time.sleep(6 * 60 * 60)  # Sleep for 6 hours
    driver.quit()

# Start a thread to close the browser after 6 hours
close_thread = Thread(target=close_browser_after_delay)
close_thread.start()

# Keep the browser open
input("Press Enter to close the browser...")

driver.quit()
