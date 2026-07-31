import socket
import sys
from datetime import datetime

def get_target():
    if len(sys.argv) == 2:
        return sys.argv[1]
    else:
        print("Usage: python3 port_scanner.py <target_ip_or_hostname>")
        sys.exit(1)

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.error:
        return False

def main():
    target = get_target()
    
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Error: Could not resolve hostname.")
        sys.exit(1)
    
    print("-" * 50)
    print(f"Scanning target: {target_ip}")
    print(f"Time started: {datetime.now()}")
    print("-" * 50)
    
    open_ports = []
    for port in range(1, 1025):
        if scan_port(target_ip, port):
            open_ports.append(port)
            print(f"Port {port}: OPEN")
    
    print("-" * 50)
    print(f"Scan completed at: {datetime.now()}")
    print(f"Total open ports found: {len(open_ports)}")
    
    if open_ports:
        print(f"Open ports: {open_ports}")
    else:
        print("No open ports found.")
    print("-" * 50)

if __name__ == "__main__":
    main()
