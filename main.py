
from pathlib import Path
from collections import Counter
from datetime import datetime

# ZERIQ TERMINAL COLORS
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
RESET = "\033[0m"

LOG_FILE = Path(__file__).with_name("sample_logs.txt")
REPORT_FILE = Path(__file__).with_name("security_report.txt")


def banner():
    print(CYAN + r"""
 ______ __________ _____  ____
|___  /|  ____|  __ \_   _|/ __ \
   / / | |__  | |__) || || |  | |
  / /  |  __| |  _  / | || |  | |
 / /__ | |____| | \ \_| || |__| |
/_____||______|_|  \_\_____\___\_\

          ZERIQ LOG ANALYZER
                VERSION 2.0
""" + RESET)

    print("=" * 50)
    print(" Developer: ZERIQ")
    print(" Mode: Defensive Log Analysis")
    print("=" * 50)


def load_logs():
    if not LOG_FILE.exists():
        print(RED + "[!] Sample log file not found." + RESET)
        return []

    try:
        with LOG_FILE.open("r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except OSError:
        print(RED + "[!] Could not read log file." + RESET)
        return []


def analyze_logs():
    logs = load_logs()

    if not logs:
        return

    failed = []
    successful = 0
    errors = 0
    warnings = 0
    ip_counts = Counter()
    invalid_lines = []

    for line in logs:
        try:
            datetime.strptime(line[:19], "%Y-%m-%d %H:%M:%S")
        except ValueError:
            invalid_lines.append(line)
            continue

        if "Failed login" in line:
            failed.append(line)

        if "Login successful" in line:
            successful += 1

        if "ERROR" in line:
            errors += 1

        if "WARNING" in line:
            warnings += 1

        if "IP:" in line:
            ip = line.split("IP:")[-1].strip()
            ip_counts[ip] += 1

    print(GREEN + "\n[+] ANALYSIS COMPLETE" + RESET)
    print("=" * 50)

    print(f"Total entries:       {len(logs)}")
    print(f"Successful logins:   {successful}")
    print(f"Failed logins:       {len(failed)}")
    print(f"Warnings:            {warnings}")
    print(f"Errors:              {errors}")
    print(f"Unique IP addresses: {len(ip_counts)}")

    print("\n" + CYAN + "SECURITY SEVERITY REPORT" + RESET)
    print("-" * 50)

    alerts = []

    for ip, count in ip_counts.most_common():
        if count >= 4:
            severity = "HIGH"
            color = RED
        elif count >= 2:
            severity = "MEDIUM"
            color = YELLOW
        else:
            severity = "LOW"
            color = GREEN

        alert = f"[{severity}] {ip}: {count} events"
        alerts.append(alert)
        print(color + alert + RESET)

    print("\n" + CYAN + "FAILED LOGIN EVENTS" + RESET)
    print("-" * 50)

    for event in failed:
        print(RED + event + RESET)

    if invalid_lines:
        print(YELLOW + f"\n[!] Invalid log lines: {len(invalid_lines)}" + RESET)

    report = {
        "logs": len(logs),
        "successful": successful,
        "failed": len(failed),
        "warnings": warnings,
        "errors": errors,
        "unique_ips": len(ip_counts),
        "alerts": alerts,
        "failed_events": failed,
        "invalid_lines": invalid_lines
    }

    return report


def export_report(report):
    if not report:
        print(RED + "No analysis available to export." + RESET)
        return

    try:
        with REPORT_FILE.open("w", encoding="utf-8") as file:
            file.write("ZERIQ SECURITY ANALYSIS REPORT\n")
            file.write("=" * 45 + "\n")
            file.write(f"Generated: {datetime.now()}\n\n")

            file.write("STATISTICS\n")
            file.write("-" * 45 + "\n")
            file.write(f"Total entries: {report['logs']}\n")
            file.write(f"Successful logins: {report['successful']}\n")
            file.write(f"Failed logins: {report['failed']}\n")
            file.write(f"Warnings: {report['warnings']}\n")
            file.write(f"Errors: {report['errors']}\n")
            file.write(f"Unique IP addresses: {report['unique_ips']}\n")

            file.write("\nSEVERITY ALERTS\n")
            file.write("-" * 45 + "\n")

            for alert in report["alerts"]:
                file.write(alert + "\n")

            file.write("\nFAILED LOGIN EVENTS\n")
            file.write("-" * 45 + "\n")

            for event in report["failed_events"]:
                file.write(event + "\n")

            file.write("\nINVALID LOG LINES\n")
            file.write("-" * 45 + "\n")

            for line in report["invalid_lines"]:
                file.write(line + "\n")

        print(GREEN + f"\n[+] Report saved: {REPORT_FILE.name}" + RESET)

    except OSError:
        print(RED + "[!] Could not save report." + RESET)


def view_logs():
    logs = load_logs()

    if not logs:
        return

    print(CYAN + "\nRAW SECURITY LOGS" + RESET)
    print("-" * 50)

    for line in logs:
        print(line)


def main():
    last_report = None

    while True:
        banner()

        print(WHITE + """
 [1] Analyze Security Logs
 [2] View Raw Logs
 [3] Export Security Report
 [0] Exit
""" + RESET)

        choice = input(CYAN + "ZERIQ > " + RESET).strip()

        if choice == "1":
            last_report = analyze_logs()

        elif choice == "2":
            view_logs()

        elif choice == "3":
            export_report(last_report)

        elif choice == "0":
            print("\nClosing ZERIQ Log Analyzer...")
            break

        else:
            print(RED + "[!] Invalid selection." + RESET)

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nZERIQ Log Analyzer closed.")
