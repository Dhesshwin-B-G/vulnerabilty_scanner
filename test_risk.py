from scanner.risk_analyser import analyse_risk

services = [
    "SSH",
    "HTTP",
    "FTP",
    "MySQL",
    "Unknown Service"
]

for service in services:

    result = analyse_risk(service)

    print(f"\nService: {service}")
    print(f"Risk: {result['risk']}")
    print(f"Description: {result['description']}")