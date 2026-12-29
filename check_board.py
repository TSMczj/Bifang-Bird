"""Check the specified UNO Q only. No login or movement commands."""
import argparse
import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor

def check(target):
    address, port = target
    try:
        with socket.create_connection((address, port), timeout=3):
            return f"{port} TCP open"
    except OSError as error:
        return f"{port} unavailable ({error})"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ip", type=ipaddress.IPv4Address)
    args = parser.parse_args()
    with ThreadPoolExecutor(3) as pool:
        for result in pool.map(check, [(str(args.ip), port) for port in (22, 80, 9527)]):
            print(result)
