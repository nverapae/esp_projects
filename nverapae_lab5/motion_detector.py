import network
from machine import Pin, I2C, Timer
import time
import urequests
from neopixel import NeoPixel
import struct
import time
import gc

class MPU6050:
    MPU6050_ADDR = 0x68

    REG_PWR_MGMT_1 = 0x6B
    REG_ACCEL_XOUT_H = 0x3B

    ACCEL_SCALE = 16384.0   # +/- 2g
    GYRO_SCALE = 131.0      # +/- 250 deg/s

    def __init__(self, i2c, addr=MPU6050_ADDR):
        self.i2c = i2c
        self.addr = addr

        # Wake device
        self._write_byte(self.REG_PWR_MGMT_1, 0x00)
        time.sleep_ms(100)

    def _write_byte(self, reg, data):
        self.i2c.writeto_mem(self.addr, reg, bytes([data]))

    def _read_bytes(self, reg, length):
        return self.i2c.readfrom_mem(self.addr, reg, length)

    def read_raw_accel(self):
        data = self._read_bytes(self.REG_ACCEL_XOUT_H, 6)
        ax, ay, az = struct.unpack('>hhh', data)
        return ax, ay, az

    def read_raw_gyro(self):
        data = self._read_bytes(0x43, 6)
        gx, gy, gz = struct.unpack('>hhh', data)
        return gx, gy, gz

    def read_temperature(self):
        data = self._read_bytes(0x41, 2)
        (temp_raw,) = struct.unpack('>h', data)
        return (temp_raw / 340.0) + 36.53

    def get_accel(self):
        ax, ay, az = self.read_raw_accel()
        return ax / self.ACCEL_SCALE, ay / self.ACCEL_SCALE, az / self.ACCEL_SCALE

    def get_gyro(self):
        gx, gy, gz = self.read_raw_gyro()
        return gx / self.GYRO_SCALE, gy / self.GYRO_SCALE, gz / self.GYRO_SCALE

    def get_all(self):
        """Returns accel(g), gyro(deg/s), temp(C)"""
        ax, ay, az = self.get_accel()
        gx, gy, gz = self.get_gyro()
        temp = self.read_temperature()
        return ax, ay, az, gx, gy, gz, temp

def sendcallback(t):
    global req_flag
    req_flag = True


# ESP32 Feather S3 Mini:
# SDA = GPIO 22
# SCL = GPIO 14
wlan = network.WLAN(network.STA_IF)
wlan.active(False) 
wlan.active(True)
wlan.connect("DESKTOP-B2HQ6Q1", "U7s822/5")

neo_pwr = Pin(2, Pin.OUT)
neo_clr = Pin(0, Pin.OUT)
neo_pwr.value(1)
np = NeoPixel(neo_clr, 1)
np[0] = (255, 0, 0)
np.write()

req_flag = False

sensor_active = False

while (not wlan.isconnected()):
    print("Connecting to network...")
    time.sleep(1)

print("Connected to:" + wlan.config("ssid"))
print("IP Address:" + wlan.ifconfig()[0])

i2c = I2C(0, scl=Pin(14), sda=Pin(22), freq=400000)
mpu = MPU6050(i2c)

sendtim = Timer(3)
sendtim.init(period = 30000, callback=sendcallback)

while True:
    ax, ay, az = mpu.get_accel()
    gx, gy, gz = mpu.get_gyro()
    temp = mpu.read_temperature()
    
    if (sensor_active):
        print("Accel (g):  ", ax, ay, az)
        print("Gyro (deg/s):", gx, gy, gz)
        print("Temp (C):   ", temp)
        print("----")

    if (ax > .2 or ay > .2 or az > 1) and sensor_active:
        gc.collect()
        urequests.post(url='https://maker.ifttt.com/trigger/req_accel/with/key/b7bwtoZFgSd9RmEoJxs9vU')

    if (req_flag):
        gc.collect()
        req = urequests.get(url='https://api.thingspeak.com/channels/3200585/fields/1.json?api_key=MUH0HYCJAXMIB7K7&results=2')
        print(req.text)
        print(req.text[-5])
        if(req.text[-5] == '1'):
            sensor_active = True
            np[0] = (0, 255, 0)
            np.write()
        else:
            sensor_active = False
            np[0] = (255, 0, 0)
            np.write()

        req_flag = False

    time.sleep(1)
