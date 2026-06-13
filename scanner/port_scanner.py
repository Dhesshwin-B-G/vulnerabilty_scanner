import socket
def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.1)
        result = sock.connect_ex((target, port))
        
        if result == 0:
            return True
        else :
            return False

    except socket.error:
        return False

def scan_ports(target, start_port, end_port):
    open_ports = []
    print(f"Scanning {target} for open ports...")

    for i in range(start_port, end_port+1):
        if scan_port(target, i):
            print(f"Port {i} is open")
            open_ports.append(i)
    
    return open_ports