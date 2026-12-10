
from datetime import datetime

def generate_report():

    report = f"""
================================
       WIFI SECURITY LAB
       SECURITY REPORT
================================

Date: {datetime.now()}

Assessment Mode: Simulation

Network 1: Lab_WiFi_1
Security: WPA3
Risk Level: LOW

Network 2: Lab_WiFi_2
Security: WPA2
Risk Level: LOW

Network 3: Lab_WiFi_3
Security: WEP
Risk Level: HIGH

Network 4: Lab_WiFi_4
Security: OPEN
Risk Level: HIGH

--------------------------------
SECURITY RECOMMENDATIONS
--------------------------------

1. Use WPA3 whenever supported.
2. Use strong and unique passwords.
3. Avoid outdated WEP encryption.
4. Avoid open WiFi networks.
5. Update router firmware regularly.

--------------------------------
This is a simulated assessment.
No real WiFi networks were scanned.
================================
"""

    with open("reports/security_report.txt", "w") as file:
        file.write(report)

    print("Security report generated successfully!")
    print("Location: reports/security_report.txt")


if __name__ == "__main__":
    generate_report()
