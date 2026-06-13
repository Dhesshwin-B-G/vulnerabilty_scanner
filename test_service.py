from scanner.service_detector import detect_service

ports = [22, 80, 443, 3306, 9999]

for port in ports:
    service = detect_service("localhost", port)

    print(f"Port {port} -> {service}")