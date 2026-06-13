def generate_report(target, results):

    report_path = "output/scan_report.txt"

    with open(report_path, "w") as file:

        file.write("=" * 50 + "\n")
        file.write("VULNERABILITY SCAN REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Target: {target}\n\n")

        for result in results:

            line1 = f"Port: {result['port']}\n"
            line2 = f"Service: {result['service']}\n"
            line3 = f"Risk: {result['risk']}\n"
            line4 = f"Description: {result['description']}\n"
            line5 = "-" * 50 + "\n"

            file.write(line1)
            file.write(line2)
            file.write(line3)
            file.write(line4)
            file.write(line5)

            print(line1)
            print(line2)
            print(line3)
            print(line4)
            print(line5)

    print(f"\n[+] Report saved to {report_path}")