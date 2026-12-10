
def assess_wifi(name, security):
    security = security.upper()

    if security == "WPA3":
        risk = "LOW"
        message = "Modern security protocol"

    elif security == "WPA2":
        risk = "LOW"
        message = "Generally secure; use a strong password"

    elif security == "WEP":
        risk = "HIGH"
        message = "Outdated and insecure encryption"

    elif security == "OPEN":
        risk = "HIGH"
        message = "No Wi-Fi encryption enabled"

    else:
        risk = "UNKNOWN"
        message = "Security type not recognized"

    return {
        "name": name,
        "security": security,
        "risk": risk,
        "message": message
    }


if __name__ == "__main__":

    networks = [
        ("Lab_WiFi_1", "WPA3"),
        ("Lab_WiFi_2", "WPA2"),
        ("Lab_WiFi_3", "WEP"),
        ("Lab_WiFi_4", "OPEN")
    ]

    print("=== WIFI SECURITY ASSESSMENT ===")

    for name, security in networks:
        result = assess_wifi(name, security)

        print("\nNetwork:", result["name"])
        print("Security:", result["security"])
        print("Risk:", result["risk"])
        print("Report:", result["message"])
