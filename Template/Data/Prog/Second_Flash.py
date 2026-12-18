
#!/usr/bin/env python3
"""
Flash ESP32-S3 HEX firmware with encryption and show live progress.

Usage:
    python flash5.py COM3 FCT_Release_v1.1.0.hex
"""

import importlib.util
import os
import subprocess
import sys

OFFSET = "0x0"


def get_python():
    """Prefer python.exe over pythonw.exe."""
    exe = sys.executable

    if exe.lower().endswith("pythonw.exe"):
        candidate = exe[:-len("pythonw.exe")] + "python.exe"
        if os.path.isfile(candidate):
            return candidate

    return exe


def run(cmd):
    """Run command and display live output."""
    print("\nRunning:", " ".join(cmd), "\n")

    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        text=True,
        errors="replace",
        bufsize=1
    )

    for line in proc.stdout:
        print(line, end="", flush=True)

    return proc.wait()


def main():

    if len(sys.argv) != 3:
        sys.exit(
            "Usage: python flash5.py <COM_PORT> <HEX_FILE>\n"
            "Example: python flash5.py COM3 FCT_Release_v1.1.0.hex"
        )

    port = sys.argv[1]
    firmware = sys.argv[2]

    # Find firmware file
    if not os.path.isfile(firmware):
        alt = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            firmware
        )

        if os.path.isfile(alt):
            firmware = alt
        else:
            sys.exit(f"Error: Firmware file not found: {firmware}")

    firmware = os.path.abspath(firmware)

    python = get_python()

    # Install esptool if missing
    if importlib.util.find_spec("esptool") is None:
        print("Installing esptool...")

        if run([python, "-m", "pip", "install", "esptool"]) != 0:
            sys.exit("Could not install esptool.")

    # ESP32-S3 encrypted flashing command
    cmd = [
        python,
        "-m", "esptool",
        "--chip", "esp32s3",
        "--port", port,
        "write_flash",
        "--encrypt",
        "--flash_mode", "keep",
        "--flash_freq", "keep",
        "--flash_size", "keep",
        OFFSET,
        firmware
    ]

    code = run(cmd)

    if code == 0:
        print("\nFlash complete. Press RESET on the board.")
    else:
        print("\nFlashing failed.")
        print("Check COM port, BOOT mode, USB connection and encryption configuration.")

    sys.exit(code)


if __name__ == "__main__":
    main()
