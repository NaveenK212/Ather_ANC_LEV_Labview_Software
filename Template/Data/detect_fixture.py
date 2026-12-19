import serial.tools.list_ports
import json
import os


def get_comport_list():
    device = {}
    com_ports = serial.tools.list_ports.comports()

    for i in com_ports:
        device[i.device] = i.serial_number

    cwd = os.getcwd()
    res = [f for f in os.listdir(cwd) if f.endswith('.json')]

    comport = {}
    data = {}

    for filename in res:
        with open(filename, "r") as f:
            file_data = json.load(f)

        # Combine data from all JSON files (keeps JSON order)
        data.update(file_data)

        # Match connected COM ports
        for com_port in device:
            if device[com_port] and device[com_port] in file_data.values():
                comport[com_port] = device[com_port]

        # Test-only entries
        comport.update({1: "COM2"})
        comport.update({2: "COM2"})

        if len(comport) == 4:
            break

    def find_com(serial_value):
        """Return the COM port matching a serial number, or '' if not connected."""
        for com, serial_no in comport.items():
            if serial_no == serial_value:
                return com
        return ""

    # Output follows the exact JSON order, DMM included.
    # Empty line if the device is not connected.
    lines = [find_com(value) for value in data.values()]

    return "\n".join(str(l) for l in lines)


print(get_comport_list())
