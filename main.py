#!/usr/bin/env python3

import os
import sys
import subprocess

def banner():
    print(f"""
╔═══════════════════════════════════════════════════════════╗
║          HACK TOOLS SUITE v1.0                           ║
║          Professional Penetration Testing Toolkit        ║
╚═══════════════════════════════════════════════════════════╝
    """)

def menu():
    print(f"[*] Select a tool:\n")
    print(f"1. Port Scanner")
    print(f"2. IP Locator")
    print(f"3. Subdomain Finder")
    print(f"4. Hash Generator")
    print(f"5. Network Analyzer")
    print(f"6. Wordlist Generator")
    print(f"0. Exit\n")

def run_tool(tool_num):
    tools = {
        1: ("python3 port_scanner.py -h", "Port Scanner"),
        2: ("python3 ip_locator.py -h", "IP Locator"),
        3: ("python3 subdomain_finder.py -h", "Subdomain Finder"),
        4: ("python3 hash_tools.py -h", "Hash Generator"),
        5: ("python3 network_analyzer.py -h", "Network Analyzer"),
        6: ("python3 wordlist_generator.py -h", "Wordlist Generator"),
    }
    
    if tool_num in tools:
        cmd, name = tools[tool_num]
        print(f"\n[*] {name} Help:\n")
        os.system(cmd)
        print(f"\n[*] Enter command to run (or press Enter to skip):")
        user_input = input("> ")
        
        if user_input.strip():
            try:
                os.system(user_input)
            except Exception as e:
                print(f"[-] Error: {e}")

def main():
    os.system('clear' if os.name == 'posix' else 'cls')
    banner()
    
    while True:
        menu()
        choice = input("Enter your choice: ")
        
        if choice == '0':
            print(f"\n[*] Exiting...\n")
            sys.exit(0)
        elif choice in ['1', '2', '3', '4', '5', '6']:
            run_tool(int(choice))
        else:
            print(f"[-] Invalid choice!\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n[!] Interrupted by user\n")
        sys.exit(0)
