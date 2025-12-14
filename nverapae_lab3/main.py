import network
import time
import ntptime
import machine
from machine import TouchPad, Pin
from neopixel import NeoPixel
import esp32

if machine.reset_cause() == machine.DEEPSLEEP_RESET:
    reason = esp32.wake_reason()
    if reason == esp32.ESP_SLEEP_WAKEUP_EXT0:
        print("Woke up from EXT0.")
    elif reason == esp32.ESP_SLEEP_WAKEUP_TIMER:
        print("Woke up from timer.")
    else:
        print("Woke up from another reason:", reason)

else:

    print("Normal boot.")

wlan = network.WLAN(network.STA_IF)
wlan.active(False)
wlan.active(True)
wlan.connect("DESKTOP-B2HQ6Q1 0582", "U7s822/5")

while (not wlan.isconnected()):
    print("Connecting to network...")
    time.sleep(1)

print("Connected to:" + wlan.config("ssid"))
print("IP Address:" + wlan.ifconfig()[0])

try:
    ntptime.settime()
except OSError as error:
    print(f"Error synchronizing time: {error}")

utc_seconds_offset = -4 * 3600
current_utc = time.time()
local_time_seconds = current_utc + utc_seconds_offset
local_time = time.localtime(local_time_seconds)

rtc = machine.RTC()

rtc.datetime((local_time[0], local_time[1], local_time[2],
                local_time[6], local_time[3], local_time[4],
                local_time[5], 0))


def printdate(t):
    date = rtc.datetime()
    print(f"Current Date: {date[1]:02d}/{date[2]:02d}/{date[0]:04d}")
    print(f"Current Time: {date[4]:02d}:{date[5]:02d}:{date[6]:02d} HRS")

def touchread(t):
    if (touch.read() > 500):
        neo_pwr.value(0)
        np.write()
    else:
        neo_pwr.value(1)
        np.write()

def dsstart(t):
    print("I am going to sleep for 1 minute.")
    led_board.value(0)
    time.sleep(0.1)
    machine.deepsleep(60000)

# Date timer
tim = machine.Timer(1)
tim.init(period=15000, callback=printdate)

# Neopixel setup
neo_pwr = Pin(2, Pin.OUT)
neo_clr = Pin(0, Pin.OUT)
neo_pwr.value(0)
np = NeoPixel(neo_clr, 1)
np[0] = (0, 255, 0)
np.write()

# Touchpin setup
touchtim = machine.Timer(2)
touchtim.init(period = 50, callback=touchread)

# Deep sleep setup
dstim = machine.Timer(3)
dstim.init(period = 30000, callback=dsstart)
led_board = Pin(13, Pin.OUT)
led_board.value(1)
button_val = Pin(32, Pin.IN, Pin.PULL_UP)
esp32.wake_on_ext0(pin=button_val, level=esp32.WAKEUP_ALL_LOW)


touch = TouchPad(Pin(12))


while True:
    time.sleep(1)
    


