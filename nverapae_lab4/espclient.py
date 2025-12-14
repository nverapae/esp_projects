import network
import time
import machine
import esp32
import socket

api_key = '66YYPLBTZHUG1ZQS'


send_flag = False

def httpsend():
    print("Sending HTTP post")

    temp = esp32.raw_temperature()
    hall_reading = esp32.hall_sensor()
    print(f"Temperature reading: {temp}")
    print(f"Hall sensor reading: {hall_reading}")
    host = "api.thingspeak.com"
    port = 80
    url = f"/update?api_key={api_key}&field1={temp}&field2={hall_reading}"
    req = f"GET {url} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    addr = socket.getaddrinfo(host, port)[0][-1]
    s = socket.socket()
    s.connect(addr)
    s.send(req.encode())
    resp = s.recv(1024)
    s.close()
    
def sendcallback(t):
    global send_flag
    send_flag = True

wlan = network.WLAN(network.STA_IF)
wlan.active(False) 
wlan.active(True)
wlan.connect("DESKTOP-B2HQ6Q1", "U7s822/5")

while (not wlan.isconnected()):
    print("Connecting to network...")
    time.sleep(1)

print("Connected to:" + wlan.config("ssid"))
print("IP Address:" + wlan.ifconfig()[0])

sendtim = machine.Timer(3)
sendtim.init(period = 30000, callback=sendcallback)

while True:
    time.sleep(1)
    if (send_flag):
        send_flag = False
        httpsend()
        



