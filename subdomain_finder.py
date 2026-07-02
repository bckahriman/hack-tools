#!/usr/bin/env python3

import requests
import dns.resolver
import argparse
import threading

class SubdomainFinder:
    def __init__(self, domain, wordlist=None):
        self.domain = domain
        self.found_subdomains = []
        self.lock = threading.Lock()
        
        self.default_wordlist = [
            'www', 'mail', 'ftp', 'admin', 'api', 'dev', 'staging',
            'test', 'cdn', 'static', 'upload', 'download', 'blog',
            'shop', 'forum', 'social', 'chat', 'support', 'help',
            'login', 'secure', 'backend', 'frontend', 'mobile',
            'app', 'beta', 'alpha', 'demo', 'old', 'new', 'server',
            'database', 'db', 'mail', 'smtp', 'pop', 'imap', 'ns',
            'vpn', 'proxy', 'cache', 'backup', 'test1', 'test2'
        ]
        
        self.wordlist = wordlist if wordlist else self.default_wordlist

    def check_subdomain(self, subdomain):
        full_domain = f"{subdomain}.{self.domain}"
        try:
            result = dns.resolver.resolve(full_domain, 'A')
            ip = result[0].address
            
            with self.lock:
                self.found_subdomains.append((full_domain, ip))
                print(f"[+] Found: {full_domain} -> {ip}")
                
        except:
            pass

    def find_subdomains(self, threads=50):
        print(f"\n[*] Starting subdomain enumeration for: {self.domain}")
        print(f"[*] Checking {len(self.wordlist)} subdomains\n")
        
        thread_list = []
        
        for subdomain in self.wordlist:
            thread = threading.Thread(target=self.check_subdomain, args=(subdomain,))
            thread_list.append(thread)
            thread.start()
            
            if len(thread_list) >= threads:
                for t in thread_list:
                    t.join()
                thread_list = []
        
        for t in thread_list:
            t.join()
        
        print(f"\n[✓] Enumeration completed!")
        print(f"[✓] Found {len(self.found_subdomains)} subdomains\n")
        
        if self.found_subdomains:
            print("Found Subdomains:")
            for domain, ip in sorted(self.found_subdomains):
                print(f"  {domain} -> {ip}")

    def brute_force_api(self):
        print(f"\n[*] Checking Certificate Transparency Logs...\n")
        try:
            url = f"https://crt.sh/?q=%25.{self.domain}&output=json"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            subdomains = set()
            for entry in data:
                names = entry.get('name_value', '').split('\n')
                for name in names:
                    name = name.strip('*. ')
                    if self.domain in name:
                        subdomains.add(name)
            
            print(f"[+] Found {len(subdomains)} subdomains from CT logs\n")
            for sub in sorted(subdomains):
                print(f"  {sub}")
                
        except Exception as e:
            print(f"[-] Error: {e}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Subdomain Finder Tool')
    parser.add_argument('domain', help='Target domain')
    parser.add_argument('-w', '--wordlist', help='Custom wordlist file')
    parser.add_argument('-c', '--cert', action='store_true', help='Use Certificate Transparency')
    parser.add_argument('-t', '--threads', type=int, default=50, help='Number of threads')
    
    args = parser.parse_args()
    
    finder = SubdomainFinder(args.domain)
    
    if args.cert:
        finder.brute_force_api()
    else:
        finder.find_subdomains(args.threads)
