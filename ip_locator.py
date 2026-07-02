#!/usr/bin/env python3

import requests
import json
import argparse
import socket

class IPLocator:
    def __init__(self, ip):
        self.ip = ip

    def get_location(self):
        print(f"\n[*] Locating IP: {self.ip}\n")
        
        try:
            url = f"http://ip-api.com/json/{self.ip}"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if data.get('status') == 'success':
                print(f"[+] IP: {data.get('query')}")
                print(f"[+] Country: {data.get('country')}")
                print(f"[+] Country Code: {data.get('countryCode')}")
                print(f"[+] Region: {data.get('region')}")
                print(f"[+] City: {data.get('city')}")
                print(f"[+] Latitude: {data.get('lat')}")
                print(f"[+] Longitude: {data.get('lon')}")
                print(f"[+] ISP: {data.get('isp')}")
                print(f"[+] Timezone: {data.get('timezone')}")
                print(f"[+] AS: {data.get('as')}\n")
                
                return data
            else:
                print("[-] Invalid IP or connection error\n")
                
        except Exception as e:
            print(f"[-] Error: {e}\n")

    def reverse_dns(self):
        print(f"[*] Reverse DNS lookup for {self.ip}")
        try:
            hostname = socket.gethostbyaddr(self.ip)
            print(f"[+] Hostname: {hostname[0]}\n")
        except:
            print("[-] Reverse DNS lookup failed\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='IP Locator Tool')
    parser.add_argument('ip', help='IP address to locate')
    parser.add_argument('-r', '--reverse', action='store_true', help='Perform reverse DNS lookup')
    
    args = parser.parse_args()
    
    locator = IPLocator(args.ip)
    locator.get_location()
    
    if args.reverse:
        locator.reverse_dns()
