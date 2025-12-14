from machine import Pin
from time import sleep
from neopixel import NeoPixel

button_val = Pin(38, Pin.IN)
neo_pwr = Pin(2, Pin.OUT)
neo_clr = Pin(0, Pin.OUT)
neo_pwr.value(1)
np = NeoPixel(neo_clr, 1)
times_pressed = 0
np[0] = (255, 0, 0)
np.write()
pressed_flag = 0

while times_pressed < 5:
    print(button_val.value())
    if button_val.value() == 0:
        if pressed_flag == 0:
            np[0] = (0, 255, 0)
            np.write()
            pressed_flag = 1
            times_pressed += 1
    else:
        np[0] = (255, 0, 0)
        np.write()
        pressed_flag = 0
    sleep(0.5)

print("You have successfully implemented LAB1!")