import pydirectinput
import time

# --- CONFIGURATION ---
pydirectinput.FAILSAFE = True
pydirectinput.PAUSE = 0.05 
HORIZON_PULL_UP = -400 

def hard_reset_camera():
    print("Slamming camera to floor for calibration...")
    pydirectinput.moveRel(0, 2000, relative=True, duration=0.4)
    time.sleep(0.3)
    print("Leveling to horizon...")
    pydirectinput.moveRel(0, HORIZON_PULL_UP, relative=True, duration=0.4)
    time.sleep(0.2)

def move_small_right():
    pydirectinput.moveRel(150, 0, relative=True, duration=0.3)

def run_automation():
    print("INITIALIZING: 5 seconds to switch to Minecraft...")
    time.sleep(5)
    
    cycle_count = 1

    while True:
        print(f"\n--- STARTING CYCLE #{cycle_count} ---")
        hard_reset_camera()

        # PHASE 1: Rotations and Right Clicks
        for i in range(3):
            pydirectinput.rightClick()
            print(f"Action {i+1}: Turning Right...")
            move_small_right()
            time.sleep(0.5)
        
        pydirectinput.rightClick()
        print("Returning to horizontal center...")
        pydirectinput.moveRel(-450, 0, relative=True, duration=0.5)

        # PHASE 2: Long Wait
        print("Waiting 7.5 minutes...")
        time.sleep(7.5 * 60)
        
        # --- FIXED COMMAND LOGIC ---
        print("Opening command menu...")
        pydirectinput.press('/')  # In Minecraft, '/' opens the chat with the slash already typed
        time.sleep(1.0)           # Wait for the UI to stabilize
        pydirectinput.write('sts') # We only type 'sts' because the / is already there
        time.sleep(0.5)
        pydirectinput.press('enter')
        time.sleep(3.0) 

        # PHASE 3: Menu Interactions
        menu_steps = [
            ((571, 357), (613, 356), 120),
            ((606, 360), (613, 356), 120),
            ((651, 359), (613, 356), 120),
            ((717, 353), (613, 356), 120),
            ((752, 357), (613, 356), 120),
            ((794, 352), (613, 356), 120)
        ]

        for i, (button, target, wait) in enumerate(menu_steps, 1):
            pydirectinput.moveTo(button[0], button[1])
            pydirectinput.click()
            time.sleep(1.2)
            pydirectinput.moveTo(target[0], target[1])
            pydirectinput.click()
            print(f"Step {i}/6 complete. Waiting 2 minutes...")
            time.sleep(wait)

        pydirectinput.press('esc')
        print(f"--- CYCLE #{cycle_count} COMPLETE ---")
        cycle_count += 1
        time.sleep(2)

if __name__ == "__main__":
    try:
        run_automation()
    except KeyboardInterrupt:
        print("\n[STOPPED] Script terminated.")