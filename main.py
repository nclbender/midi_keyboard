from dotenv import load_dotenv
import os
import mido
from pynput.keyboard import Key, Controller
import time

load_dotenv()
print("backend: ", os.getenv("PYNPUT_BACKEND_KEYBOARD"))


def main():
    time.sleep(3)
    keyboard = Controller()
    keyboard.press('a')
    print("pressed")
    keyboard.release('a')
    print("released")


if __name__ == "__main__":
    main()