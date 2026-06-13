import socket
COMMON_SERVICES = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Proxy"
}

def detect_service(target,port):
    if port in COMMON_SERVICES:
        return COMMON_SERVICES[port]

    else:
        try:
            return socket.getservbyport(port, 'tcp')
        except:
            return "Unknown"