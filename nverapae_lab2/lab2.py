import machine
from time import sleep

year = int(input("Year? "))
month = int(input("Month? "))
day = int(input("Day? "))
weekday = int(input("Weekday? ")) # 0 - Monday, ... , 6 - Sunday
hour = int(input("Hour? "))
minute = int(input("Minute? "))
second = int(input("Second? "))
ms = int(input("Microsecond? "))

# Pin 37 - adc, Pin 4 - pwm, Pin 38 - button

rtc = machine.RTC()
rtc.datetime((year, month, day, weekday, hour, minute, second, ms))
tim = machine.Timer(1)
adctim = machine.Timer(2)
dbtim = machine.Timer(3)

adc = machine.ADC(37)

pwm = machine.PWM(4, freq=10, duty_u16=32768)

button = machine.Pin(38, machine.Pin.IN, machine.Pin.PULL_UP)
val = 0
button_state = False
state = 0


def button_pressed(t):
    global state
    state = machine.disable_irq()
    dbtim.init(mode=machine.Timer.ONE_SHOT, period=50, callback=debounced_button)

def debounced_button(t):
    global button_state, state
    button_state = not button_state
    machine.enable_irq(state)


def printdate(t):
    date = rtc.datetime()
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    print("Current Date: " + weekdays[date[3]] + ", " + str(date[1]) + "/" + str(date[2]) + "/" + str(date[0]))
    print(f"Current Time: {date[4]:02d}:{date[5]:02d}:{date[6]:02d}")


def readpot(t):
    global curr_freq, button_state, curr_duty
    val = adc.read_uv()
    if button_state:
        pwm.freq(int(1 + 9 * val / (3 * 10 ** 6)))
    else:
        pwm.duty_u16(int(32768 * 2 * val / (4 * 10 ** 6)))


tim.init(period=30000, callback=printdate)
adctim.init(period=100, callback=readpot)
button_irq = button.irq(trigger=machine.Pin.IRQ_FALLING, handler=button_pressed)

while True:
    sleep(1)
