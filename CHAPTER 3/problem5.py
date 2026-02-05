import os
import platform
import subprocess
import datetime

# -----------------------------
# Utility Functions
# -----------------------------

def run_command(command):
    try:
        output = subprocess.check_output(
            command,
            shell=True,
            stderr=subprocess.DEVNULL,
            universal_newlines=True
        )
        return output.strip()
    except Exception:
        return ""

def get_os():
    return platform.system()

# -----------------------------
# Firewall Check
# -----------------------------

def check_firewall(os_name):
    if os_name == "Windows":
        output = run_command("netsh advfirewall show allprofiles")
        if "State ON" in output:
            return "ENABLED", 0
        else:
            return "DISABLED", 3

    elif os_name == "Linux":
        output = run_command("ufw status")
        if "Status: active" in output:
            return "ENABLED", 0
        elif output:
            return "DISABLED", 3
        else:
            return "NOT FOUND", 2

    return "UNKNOWN", 1

# -----------------------------
# Antivirus Check
# -----------------------------

def check_antivirus(os_name):
    if os_name == "Windows":
        output = run_command("sc query WinDefend")
        if "RUNNING" in output:
            return "DETECTED", 0
        else:
            return "NOT DETECTED", 3

    elif os_name == "Linux":
        output = run_command("which clamscan")
        if output:
            return "DETECTED", 0
        else:
            return "NOT DETECTED", 3

    return "UNKNOWN", 1

# -----------------------------
# System Update Check
# -----------------------------

def check_updates(os_name):
    if os_name == "Windows":
        output = run_command("wmic qfe get InstalledOn")
        lines = output.splitlines()
        dates = []

        for line in lines:
            try:
                date = datetime.datetime.strptime(line.strip(), "%m/%d/%Y")
                dates.append(date)
            except Exception:
                pass

        if dates:
            last_update = max(dates)
            days_diff = (datetime.datetime.now() - last_update).days
            if days_diff <= 30:
                return "UPDATED", 0
            else:
                return "OUTDATED", 2
        else:
            return "UNKNOWN", 1

    elif os_name == "Linux":
        output = run_command("apt list --upgradable")
        if "upgradable" in output:
            return "OUTDATED", 2
        else:
            return "UPDATED", 0

    return "UNKNOWN", 1

# -----------------------------
# Password Policy Check
# -----------------------------

def check_password_policy(os_name):
    if os_name == "Windows":
        output = run_command("net accounts")
        if "Minimum password length" in output:
            for line in output.splitlines():
                if "Minimum password length" in line:
                    length = int(line.split()[-1])
                    if length >= 8:
                        return "STRONG POLICY", 0
                    else:
                        return "WEAK POLICY", 2
        return "UNKNOWN", 1

    elif os_name == "Linux":
        try:
            with open("/etc/login.defs", "r") as f:
                data = f.read()
            if "PASS_MIN_LEN" in data:
                for line in data.splitlines():
                    if "PASS_MIN_LEN" in line:
                        length = int(line.split()[-1])
                        if length >= 8:
                            return "STRONG POLICY", 0
                        else:
                            return "WEAK POLICY", 2
            return "UNKNOWN", 1
        except Exception:
            return "UNKNOWN", 1

    return "UNKNOWN", 1

# -----------------------------
# Network Exposure Check
# -----------------------------

def check_network_exposure(os_name):
    if os_name == "Windows":
        output = run_command("netstat -an")
    else:
        output = run_command("ss -tuln")

    listening_ports = output.count("LISTEN")
    if listening_ports <= 5:
        return "LOW", 0
    elif listening_ports <= 15:
        return "MODERATE", 1
    else:
        return "HIGH", 2

# -----------------------------
# Main Analyzer
# -----------------------------

def main():
    print("\n=== Beginner Cyber Hygiene Analyzer ===\n")

    os_name = get_os()
    print(f"Operating System : {os_name}\n")

    total_risk = 0

    firewall_status, risk = check_firewall(os_name)
    total_risk += risk
    print(f"Firewall Status        : {firewall_status}")

    av_status, risk = check_antivirus(os_name)
    total_risk += risk
    print(f"Antivirus Presence     : {av_status}")

    update_status, risk = check_updates(os_name)
    total_risk += risk
    print(f"System Update Status   : {update_status}")

    password_status, risk = check_password_policy(os_name)
    total_risk += risk
    print(f"Password Policy        : {password_status}")

    network_status, risk = check_network_exposure(os_name)
    total_risk += risk
    print(f"Network Exposure Level : {network_status}")

    print("\n-------------------------------------")

    if total_risk <= 2:
        rating = "GOOD"
    elif total_risk <= 5:
        rating = "MODERATE"
    else:
        rating = "POOR"

    print(f"Overall Risk Score     : {total_risk}")
    print(f"Cyber Hygiene Rating   : {rating}")

    print("\nRecommendations:")
    if firewall_status != "ENABLED":
        print("- Enable system firewall")
    if av_status != "DETECTED":
        print("- Install or activate antivirus software")
    if update_status != "UPDATED":
        print("- Apply latest system updates")
    if password_status != "STRONG POLICY":
        print("- Strengthen password policies")
    if network_status == "HIGH":
        print("- Reduce unnecessary open network services")

    print("\n=== Analysis Complete ===\n")

# -----------------------------
# Entry Point
# -----------------------------

if __name__ == "__main__":
    main()