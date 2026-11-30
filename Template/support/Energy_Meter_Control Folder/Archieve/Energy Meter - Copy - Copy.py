import time
from pymodbus.client import ModbusSerialClient

PORT = "COM4"
BAUDRATE = 9600
SLAVE_ID = 1

client = ModbusSerialClient(
    port=PORT,
    baudrate=BAUDRATE,
    bytesize=8,
    parity="N",
    stopbits=1,
    timeout=2
)

if client.connect():

    print("Connected to ELITE 300")
    print("Scanning registers 130 to 180...\n")

    for address in range(130, 181, 2):

        result = client.read_holding_registers(
            address=address,
            count=2,
            device_id=SLAVE_ID
        )

        if not result.isError():
            print(f"Address {address}: {result.registers}")
        else:
            print(f"Address {address}: Error")

    client.close()

else:
    print("Unable to connect")
