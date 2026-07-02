#!/usr/bin/env python3

import ipaddress
import argparse

class NetworkAnalyzer:
    def __init__(self, network):
        try:
            self.network = ipaddress.ip_network(network, strict=False)
        except ValueError as e:
            print(f"[-] Invalid network: {e}")
            exit(1)

    def analyze(self):
        print(f"\n[*] Analyzing Network: {self.network}\n")
        
        print(f"[+] Network Address: {self.network.network_address}")
        print(f"[+] Broadcast Address: {self.network.broadcast_address}")
        print(f"[+] Netmask: {self.network.netmask}")
        print(f"[+] CIDR: /{self.network.prefixlen}")
        print(f"[+] Host Count: {self.network.num_addresses - 2}")
        print(f"[+] Usable Host Range: {self.network.network_address + 1} to {self.network.broadcast_address - 1}")
        print(f"[+] Version: IPv{self.network.version}")
        print(f"[+] Is Private: {self.network.is_private}")
        print(f"[+] Is Loopback: {self.network.is_loopback}\n")

    def list_hosts(self, limit=20):
        print(f"[*] First {limit} usable hosts:\n")
        for i, host in enumerate(self.network.hosts()):
            if i >= limit:
                print(f"  ... and {self.network.num_addresses - limit - 2} more")
                break
            print(f"  {host}")
        print()

    def subnetting(self, num_subnets):
        print(f"[*] Dividing into {num_subnets} subnets:\n")
        try:
            new_prefix = self.network.prefixlen + (num_subnets.bit_length() - 1) if num_subnets > 1 else self.network.prefixlen
            subnets = list(self.network.subnets(new_prefix=new_prefix))
            for i, subnet in enumerate(subnets[:num_subnets]):
                print(f"  Subnet {i+1}: {subnet}")
            print()
        except Exception as e:
            print(f"[-] Error: {e}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Network Analyzer Tool')
    parser.add_argument('network', help='Network (e.g., 192.168.1.0/24)')
    parser.add_argument('-l', '--list', type=int, help='List first N hosts')
    parser.add_argument('-s', '--subnet', type=int, help='Divide into N subnets')
    
    args = parser.parse_args()
    
    analyzer = NetworkAnalyzer(args.network)
    analyzer.analyze()
    
    if args.list:
        analyzer.list_hosts(args.list)
    
    if args.subnet:
        analyzer.subnetting(args.subnet)
