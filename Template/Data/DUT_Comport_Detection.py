
import serial.tools.list_ports
import re

DUT_COMPORT = None

# MAC-address-style serial number pattern
pattern = r'^[0-9A-Fa-f]{2}(:[0-9A-Fa-f]{2}){5}$'

# Scan all available COM ports
ports = serial.tools.list_ports.comports()

for port in ports:
    serial_no = port.serial_number

    if serial_no and re.match(pattern, serial_no):
        DUT_COMPORT = port.device

        #print("Serial Number:", serial_no)
        print(DUT_COMPORT)
        break

if DUT_COMPORT:
    print()
else:
    print()
