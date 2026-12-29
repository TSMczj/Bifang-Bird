"""Offline serial loopback test. Never opens a physical port."""
import serial
from serial.tools import list_ports

if __name__ == "__main__":
    with serial.serial_for_url("loop://", timeout=1) as port:
        data = b"bifang-test"
        port.write(data)
        if port.read(len(data)) != data:
            raise RuntimeError("Serial loopback failed")
    print("Serial loopback OK")
    print("Available ports:", [p.device for p in list_ports.comports()])
