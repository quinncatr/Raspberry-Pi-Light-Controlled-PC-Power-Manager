import RPi.GPIO as GPIO
import time
import paramiko
from wakeonlan import send_magic_packet

ip = "<ip>"
user = "<user>"
secret = "<password>"
address = "<mac address>"

GPIO.setmode(GPIO.BCM)
GPIO.setup(4, GPIO.IN)

def shutdown():
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(ip, username=user, password=secret)
        ssh.exec_command("shutdown /s /t 0")
        ssh.close()
    except Exception as e:
        print("Shutdown failed")

def wakeup():
    try:
        send_magic_packet(address)
    except Exception as e:
        print("Wakeup failed")

try:
    last = None
    while True:
        curr = GPIO.input(4)
        if curr != last:
            if curr == 1:
                shutdown()
            elif curr == 0:
                wakeup()
                time.sleep(10)
            last = curr
        time.sleep(0.1)

except KeyboardInterrupt:
    print("Exit")

finally:
    GPIO.cleanup()
