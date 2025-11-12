import pyautogui
import time
import random
import sys

def simulate_human_typing(text, min_delay=0.0001, max_delay=0.001):
    """
    Types text character by character with a random delay 
    to simulate natural human typing.
    """
    for char in text:
        pyautogui.write(char)
        # specific check: if it's a space, pause slightly longer
        if char == ' ':
            time.sleep(random.uniform(min_delay, max_delay + 0.1))
        else:
            time.sleep(random.uniform(min_delay, max_delay))

def main():
    print("--- Video Recording Auto-Typer ---")
    print("1. Enter the text you want to type below.")
    print("2. You will have 5 seconds to switch windows and click the text box.")
    print("3. To quit, type 'EXIT' and hit enter.")
    print("------------------------------------")
    
    # PyAutoGUI Fail-safe: 
    # Move mouse to top-left corner of screen to abort script instantly if things go wrong.
    pyautogui.FAILSAFE = True

    while True:
        try:
            user_input = input("\nInput text to type: ")
            
            if user_input.strip().upper() == 'EXIT':
                print("Exiting...")
                break
            
            print(">> SWITCH WINDOW NOW! Typing in 5 seconds... <<")
            
            # Countdown
            for i in range(5, 0, -1):
                print(f"{i}...", end=' ', flush=True)
                time.sleep(1)
            print("\nTyping...")

            # Perform the typing
            simulate_human_typing(user_input)
            
            print("\n[Done]")
            
        except KeyboardInterrupt:
            print("\nScript stopped by user.")
            sys.exit()

if __name__ == "__main__":
    main()
