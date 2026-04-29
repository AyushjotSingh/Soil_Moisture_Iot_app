import serial
import requests
import re
import time

# MODIFY THESE:
SERIAL_PORT = 'COM4'  # Use 'COMx' for Windows, '/dev/ttyUSBx' or '/dev/cu.usb...' for Mac/Linux
BAUD_RATE = 9600
GOOGLE_SCRIPT_URL = 'https://script.google.com/macros/s/YOUR_SCRIPT_ID/exec'  # your deployed Web App URL

def send_to_google(moisture):
    try:
        params = {'moisture': moisture}
        response = requests.get(GOOGLE_SCRIPT_URL, params=params)
        print(f"✅ Sent to Google Sheets: {moisture} | Response: {response.status_code}")
    except Exception as e:
        print(f"❌ Error sending data: {e}")

def main():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print(f"📡 Connected to ESP32 on {SERIAL_PORT}...\n")

        while True:
            line = ser.readline().decode('utf-8', errors='ignore').strip()
            print(f"📤 Serial: {line}")

            match = re.search(r'Moisture value: (\d+)', line)
            if match:
                moisture_value = match.group(1)
                send_to_google(moisture_value)

            time.sleep(1)

    except serial.SerialException:
        print(f"❌ Could not open serial port {SERIAL_PORT}. Is your ESP32 connected?")
    except KeyboardInterrupt:
        print("👋 Exiting...")

if _name_ == '_main_':
    main()