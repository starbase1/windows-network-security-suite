Windows 10/11 Network Security & Monitoring Suite

A lightweight, real-time network telemetry, bandwidth monitoring, and automated intrusion prevention (IPS) tool built in Python for Windows 10 and Windows 11.

Features

• Running & Listening Ports Viewer: Scans active TCP LISTEN and UDP sockets and maps every open port to its exact Windows executable (.exe) and Process ID (PID).
• Live Network Activity Feed: Real-time dashboard showing active ESTABLISHED connections, local/remote IP addresses, connection states, and owning applications.
• Live Bandwidth Speed Tracker: Measures real-time download and upload speeds (KB/s and MB/s) per network adapter (Wi-Fi, Ethernet, VPN) alongside active network process I/O rankings.
• Automated Port Guard (IPS): Continuously monitors live traffic and automatically blocks ports via Windows Defender Firewall (netsh advfirewall) when:
	• An untrusted/unknown process opens a listening port.
	• A blacklisted/suspicious remote IP connects to the machine.
	• Includes a safe Dry-Run Mode and Protected Ports guardrail (53, 80, 443, 3389, etc.) to prevent accidental lockouts.
• Manual Firewall Control & One-Click Cleanup: Quickly block/unblock specific ports or remove all rules created by the suite in one click.
• Daily Rotating CSV Snapshot Logger: Exports periodic snapshots of adapter speeds, active connections, and listening ports into ./network_logs/network_snapshot_YYYY-MM-DD.csv.

Prerequisites

• OS: Windows 10 or Windows 11
• Python: Python 3.8+ (if running from source)
• Privileges: Administrator rights (required for Windows Defender Firewall rule management)

Installation & Usage


Option A: Run from Python Source

1. Clone the repository
cd network-monitor-script
Use code with caution.
2. Install dependencies:bash
pip install psutil
Use code with caution.
3. Open Command Prompt or PowerShell as Administrator and run:bash
python win_net_suite.py
Use code with caution.

Option B: Build Standalone .exe

To compile into a portable Windows executable that automatically prompts for Administrator rights:
bash
pip install pyinstaller psutil
pyinstaller --onefile --console --uac-admin --name "WinNetSecuritySuite" win_net_suite.py
Use code with caution.
The compiled executable will be generated in the dist/ folder.

Configuration

Before enabling Live Auto-Blocking Mode, review the security lists at the top of win_net_suite.py:
• TRUSTED_PROCESSES: Add legitimate background apps on your system permitted to open listening ports.
• SUSPICIOUS_IPS: Add malicious IP addresses to block automatically.
• PROTECTED_PORTS: Critical system and web ports excluded from automated blocking.

Logs & Output

All logs are stored automatically in the ./network_logs/ directory:
• network_snapshot_YYYY-MM-DD.csv: Structured daily telemetry logs for bandwidth and active connections.
• firewall_auto_blocks.log: Audit trail of all manual and automated firewall actions.

Disclaimer
This tool modifies Windows Defender Firewall rules when blocking features are used. Always test with Dry-Run Mode first before deploying active auto-blocking on production systems.
When an unapproved background process or suspicious remote IP opens a port on a Windows workstation, standard Task Manager and passive logs rarely catch it before lateral movement begins.
I recently engineered Windows NetGuard Security & Monitoring Suite, a lightweight, zero-dependency native C binary built specifically for Windows 10/11 enterprise environments. Here is how it helps IT and SOC teams close that visibility gap immediately:
• Real-Time Port-to-Process Mapping: Identifies the exact .exe and PID behind every open TCP/UDP port alongside live KB/s adapter bandwidth.
• Sub-2-Second Automated IPS: Automatically blocks untrusted listening processes and blacklisted IPs in Windows Defender Firewall (with a safe Dry-Run mode for baseline tuning).
• Role-Separated Binaries & Anti-Tamper Security: Ships as separate Local (read-only) and Admin (UAC-elevated) executables, protected by SHA-256 authentication and a 5-strike self-destruct lockout.
• SIEM-Ready Telemetry: Exports daily rotating CSV snapshots for effortless Splunk, ELK, or QRadar ingestion.
I have attached a 1-page technical overview with full architecture details and enterprise licensing options. Would you be open to a brief 10-minute walkthrough this week to see how it runs on a test endpoint?
Best regards,
Yash Girish Lad
Software Developer & Cybersecurity Consultant
ISO/IEC 27001:2022 Lead Auditor | Certified Web Applications Pentester
Phone: +91 7057928998
Email: yashglad@zohomail.in
LinkedIn: https://www.linkedin.com/in/yash-g-203263210/


