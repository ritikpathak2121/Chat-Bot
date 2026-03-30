import pyautogui
import pyperclip 
import time
import google.generativeai as genai
# Wait 3 seconds before starting (so you can switch to the right window)
time.sleep(3)
def is_last_massage_from_sender(chat_bot, sender_name="YASH"):
    lines = [line.strip() for line in chat_bot.strip().splitlines() if line.strip()]
    if len(lines) < 2:
        return False

    # The second last line is the sender's name
    last_sender = lines[-2].lower()
    print("DEBUG last sender:", last_sender)
    return sender_name.lower() in last_sender
# Click on the icon firstṁṇṇṇ
pyautogui.moveTo(1206, 1049, duration=0.5)
pyautogui.click()
while True:
    # Drag from (662, 250) to (719, 924) to select text
    pyautogui.moveTo(662,250, duration=0.5)
    pyautogui.mouseDown()
    pyautogui.moveTo(719, 924, duration=1.5)
    pyautogui.mouseUp()

    # Copy selected text (Ctrl + C)
    pyautogui.hotkey('ctrl', 'c')
    pyautogui.click()

    # Wait a moment for clipboard to update
    time.sleep(0.5)

    # Get and print the copied text
    Chat_text = pyperclip.paste()
    print("Copied text:")
    print(Chat_text)
    if is_last_massage_from_sender(Chat_text):
        # GIVE Chat to ai Which give respose of the the user Chat

        genai.configure(api_key="AIzaSyBzSKWfWwvB9KkXcFdq3w2hrS0ftbrV_hQ")

        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(f"u are person named ritik and he give his chat to you for read whole chat and give respose in short to pesrson who talk with ritk and be real pretend like ritik {Chat_text}")
        print("\nAnswer:", response.text)

        time.sleep(2)

        #COPY THE AI REPLY
        pyperclip.copy(response.text)

        #comeback to reply box for reply
        pyautogui.click(698,969,duration=0.5)

        # paste the ai reply of chat 
        pyautogui.hotkey('ctrl','v')

        #wait  a sec for update
        pyautogui.sleep(0.5)

        pyautogui.press('enter')

