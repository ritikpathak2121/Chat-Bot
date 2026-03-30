import pyautogui
import pyperclip
import time
import google.generativeai as genai

# === CONFIGURATION ===
genai.configure(api_key="AIzaSyBzSKWfWwvB9KkXcFdq3w2hrS0ftbrV_hQ")
model = genai.GenerativeModel("gemini-2.5-flash")

#senders_name= ["anmol", "jaykunj"]

# Wait 3 seconds before starting
time.sleep(3)
def is_last_massage_from_sender(chat_bot, sender_name="kshitij singh"):
    lines = [line.strip() for line in chat_bot.strip().splitlines() if line.strip()]
    if len(lines) < 2:
        return False

    # The second last line is the sender's name
    last_sender = lines[-2].lower()
    print("DEBUG last sender:", last_sender)
    return sender_name.lower() in last_sender


print("Bot started. Press Ctrl + C to stop.\n")
pyautogui.moveTo(1206, 1049, duration=0.5)
pyautogui.click()
try:
    while True:
        # Copy chat area
        pyautogui.moveTo(696, 216, duration=0.5)
        pyautogui.mouseDown()
        pyautogui.moveTo(1842, 916, duration=1.5)
        pyautogui.mouseUp()
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.5)

        chat_text = pyperclip.paste().strip()
        if not chat_text:
            time.sleep(2)
            continue

        print("\nCopied text (last few lines):")
        print(chat_text[-200:])

        if is_last_massage_from_sender(chat_text):
            prompt = (
                f"You are Ritik. Here's your chat:\n{chat_text}\n\n"
                "Reply briefly and naturally as Ritik to the last message."
            )
            response = model.generate_content(prompt)
            ai_reply = response.text.strip()
            print("AI Reply:", ai_reply)

            pyperclip.copy(ai_reply)
            pyautogui.click(698, 969, duration=0.5)
            pyautogui.hotkey('ctrl', 'v')
            pyautogui.press('enter')

        time.sleep(5)  # avoid spamming too fast

except KeyboardInterrupt:
    print("\nProgram stopped manually. Goodbye!")
