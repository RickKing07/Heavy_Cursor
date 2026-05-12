import mouse
from playsound import playsound

while True:
    prev_mouse_location = mouse.get_position()
    if prev_mouse_location != mouse.get_position():
        playsound(r"dragging_stone.mp3")
