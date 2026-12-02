
import serial
import time

# ITECH IT-M7721 Communication
inst = serial.Serial(
    port="COM10",
    baudrate=9600,
    bytesize=serial.EIGHTBITS,
    parity=serial.PARITY_NONE,
    stopbits=serial.STOPBITS_ONE,
    timeout=2,
    write_timeout=2
)


def send_command(command):
    inst.write((command + "\n").encode())
    print("TX:", command)


def query_command(command):
    inst.write((command + "\n").encode())
    response = inst.readline().decode(errors="replace").strip()
    print("RX:", response)
    return response


try:
    print("\nConnected to ITECH IT-M7721")

    print("\nInstrument ID:")
    query_command("*IDN?")

    send_command("SYST:REM")
    send_command("NORM:MODE AC")
    send_command("NORM:WAVE SINE")

    while True:

        print("\n========== ITECH IT-M7721 ==========")
        print("1. Set AC Voltage")
        print("2. Set Frequency")
        print("3. Set RMS Current Protection")
        print("4. Set Maximum Current Protection")
        print("5. Output ON")
        print("6. Output OFF")
        print("7. Measure AC Voltage")
        print("8. Measure AC Current")
        print("9. Measure Frequency")
        print("10. Measure Power")
        print("11. Read All Settings")
        print("0. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            voltage = float(input("Enter AC Voltage (V): "))
            send_command(f"NORM:VOLT:AC {voltage}")
            query_command("NORM:VOLT:AC?")

        elif choice == "2":
            frequency = float(input("Enter Frequency (Hz): "))
            send_command(f"NORM:FREQ {frequency}")
            query_command("NORM:FREQ?")

        elif choice == "3":
            current = float(input("Enter RMS Current Protection (A): "))
            send_command(f"PROT:RMS:CURR {current}")
            query_command("PROT:RMS:CURR?")

        elif choice == "4":
            current = float(input("Enter Maximum Current Protection (A): "))
            send_command(f"PROT:MAX:CURR:LIM {current}")
            query_command("PROT:MAX:CURR:LIM?")

        elif choice == "5":
            send_command("OUTP ON")

        elif choice == "6":
            send_command("OUTP OFF")

        elif choice == "7":
            query_command("MEAS:VOLT:AC?")

        elif choice == "8":
            query_command("MEAS:CURR:AC?")

        elif choice == "9":
            query_command("MEAS:FREQ?")

        elif choice == "10":
            query_command("MEAS:POW?")

        elif choice == "11":
            print("\n--- Settings ---")
            query_command("NORM:VOLT:AC?")
            query_command("NORM:FREQ?")
            query_command("PROT:RMS:CURR?")
            query_command("PROT:MAX:CURR:LIM?")

        elif choice == "0":
            send_command("OUTP OFF")
            send_command("SYST:LOC")
            break

        else:
            print("Invalid choice")

        time.sleep(0.2)

except Exception as e:
    print("ERROR:", e)

finally:
    if inst.is_open:
        inst.close()
    print("\nSerial Port Closed")
