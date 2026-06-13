from scanner.port_scanner import scan_ports
from scanner.service_detector import detect_service
from scanner.risk_analyser import analyse_risk
from report.report_generator import generate_report


def main():

    print("=" * 50)
    print("VULNERABILITY SCANNER")
    print("=" * 50)

    target = input("\nEnter target IP or domain: ")

    print("\n[*] Scanning ports...\n")

    open_ports = scan_ports(target, 1, 1024)

    if not open_ports:
        print("[!] No open ports found.")
        return

    print(f"\n[+] Open Ports Found: {open_ports}")

    results = []

    print("\n[*] Detecting services and analysing risks...\n")

    for port in open_ports:

        service = detect_service(target, port)

        risk_info = analyse_risk(service)

        result = {
            "port": port,
            "service": service,
            "risk": risk_info["risk"],
            "description": risk_info["description"]
        }

        results.append(result)

    generate_report(target, results)

    print("\n[✓] Scan Completed Successfully")


if __name__ == "__main__":
    main()