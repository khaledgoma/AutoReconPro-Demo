#!/usr/bin/env python3
"""
[SHIELD] AUTORECON PRO - Demo Version
Professional Security Scanner (Limited Demo)
Contact: @black8400 | khaledalqinas@gmail.com
"""

import os
import sys
import socket
import subprocess
from datetime import datetime

# Colors for output
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

# Contact Info
CONTACT = {
    "telegram": "@black8400",
    "email": "khaledalqinas@gmail.com",
    "upwork": "https://www.upwork.com/freelancers/~01f085a52ae5e7058e",
    "khamsat": "https://ana.hsoub.com/dashboard/5eddbbc0-c4a4-4b32-a8cb-985f40cd4fe2"
}

def show_banner():
    print(f"""
{Colors.GREEN}{'='*60}{Colors.RESET}
{Colors.BLUE}[SHIELD] AUTORECON PRO - Demo Version{Colors.RESET}
{Colors.GREEN}{'='*60}{Colors.RESET}
{Colors.YELLOW}⚠️  DEMO VERSION - Limited Features{Colors.RESET}
{Colors.GREEN}📞 Contact for Full Version:{Colors.RESET}
   Telegram: {CONTACT['telegram']}
   Email: {CONTACT['email']}
   Upwork: {CONTACT['upwork']}
{Colors.GREEN}{'='*60}{Colors.RESET}
""")

def show_pricing():
    print(f"""
{Colors.YELLOW}💰 Full Version Pricing:{Colors.RESET}
   • Single Scan: $29.99
   • Pro Package (5 scans): $99.99
   • Source Code License: $499.99
""")

def demo_scan(target):
    print(f"\n{Colors.BLUE}🔍 Demo Scan on: {target}{Colors.RESET}\n")
    
    # Simple port scan (demo)
    print(f"{Colors.YELLOW}[1/3] Port Scan (Demo)...{Colors.RESET}")
    common_ports = [80, 443, 22, 21, 25]
    open_ports = []
    
    for port in common_ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((target, port))
            if result == 0:
                open_ports.append(port)
                print(f"    ✓ Port {port}: OPEN")
            sock.close()
        except:
            pass
    
    # Simple subdomain discovery (demo)
    print(f"\n{Colors.YELLOW}[2/3] Subdomain Discovery (Demo)...{Colors.RESET}")
    common_subs = ['www', 'mail', 'admin', 'blog', 'api']
    found = []
    
    for sub in common_subs:
        try:
            subdomain = f"{sub}.{target}"
            socket.gethostbyname(subdomain)
            found.append(subdomain)
            print(f"    ✓ Found: {subdomain}")
        except:
            pass
    
    # Demo vulnerabilities
    print(f"\n{Colors.YELLOW}[3/3] Vulnerability Detection (Demo)...{Colors.RESET}")
    print(f"    ! [DEMO] Missing: Security Headers")
    print(f"    ! [DEMO] Missing: HSTS")
    print(f"    ! [DEMO] Missing: CSP")
    
    # Summary
    print(f"\n{Colors.GREEN}{'='*60}{Colors.RESET}")
    print(f"{Colors.GREEN}📊 Demo Scan Results:{Colors.RESET}")
    print(f"   Open Ports: {len(open_ports)}")
    print(f"   Subdomains: {len(found)}")
    print(f"   Vulnerabilities: 3 (Demo)")
    print(f"{Colors.GREEN}{'='*60}{Colors.RESET}")
    
    print(f"\n{Colors.YELLOW}⚠️  This is a DEMO version!{Colors.RESET}")
    print(f"{Colors.GREEN}📞 Contact for Full Report with PDF & Solutions:{Colors.RESET}")
    print(f"   Telegram: {CONTACT['telegram']}")
    print(f"   Email: {CONTACT['email']}\n")

def main():
    show_banner()
    show_pricing()
    
    target = input(f"{Colors.BLUE}Enter target (example.com): {Colors.RESET}").strip()
    
    if not target:
        target = "example.com"
    
    demo_scan(target)

if __name__ == "__main__":
    main()
