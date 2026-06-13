import json

VULNERABILITY_DB = "database/vulnerability.json"

def analyse_risk(service):
    try:
        with open(VULNERABILITY_DB, "r") as file:
            vulnerabilities = json.load(file)

        if service in vulnerabilities:
            return vulnerabilities[service]

        return {
            "risk": "Unknown",
            "description": "No vulnerability information available."
        }

    except FileNotFoundError:
        return {
            "risk": "Error",
            "description": "Vulnerability database not found."
        }

    except json.JSONDecodeError:
        return {
            "risk": "Error",
            "description": "Invalid JSON format."
        }