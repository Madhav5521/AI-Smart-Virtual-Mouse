from src.controllers.mouse_controller import MouseController
import time

mouse = MouseController()

print("Mouse will move in 3 seconds...")
time.sleep(3)

mouse.move(500, 500)

print("Done!")