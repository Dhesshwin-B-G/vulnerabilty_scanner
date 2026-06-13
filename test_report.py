from report.report_generator import generate_report

sample_results = [
    {
        "port": 22,
        "service": "SSH",
        "risk": "Medium",
        "description": "SSH services may be vulnerable to brute-force attacks."
    },
    {
        "port": 80,
        "service": "HTTP",
        "risk": "Medium",
        "description": "HTTP traffic is unencrypted."
    }
]

generate_report(
    "scanme.nmap.org",
    sample_results
)