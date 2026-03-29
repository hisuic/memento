import pyautogui
import time
import sys

if len(sys.argv) != 2:
    print(f"Usage: {sys.argv[0]} [BATTLE_ROUND]")
    sys.exit(1)

pyautogui.move(1100, 690)

for i in range(int(sys.argv[1]) * 3):
    pyautogui.click()
    time.sleep(1)
    if i % 3 == 0:
        print(f"autobattle round: {int(i/3+1)}")
