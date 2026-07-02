#!/usr/bin/env python3

import socket
import threading
import argparse
from datetime import datetime

class PortScanner:
    def __init__(self, host, start_port=1, end_port=65535, timeout=1):
        self.host = host
        self.start_port = start_port
        self.end_port = end_port
        self.timeout = timeout
        self.open_ports = []
        self.lock = threading.Lock()
        self.common_ports = {
            21: 'FTP',
            22: 'SSH',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            3306: 'MySQL',
            5432: 'PostgreSQL',
            6379: 'Redis',
            8080: 'HTTP-Proxy',
            8443: 'HTTPS-Alt',
            27017: 'MongoDB'
        }

    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.host, port))
            
            if result == 0:
                service = self.common_ports.get(port, 'Unknown')
                with self.lock:
                    self.open_ports.append((port, service))
                    print(f"[+] Port {port} ({service}): OPEN")
            sock.close()
        except Exception as e:
            pass

    def scan(self, threads=100):
        print(f"\n[*] Scanning {self.host} from port {self.start_port} to {self.end_port}")
        print(f"[*] Start time: {datetime.now()}\n")
        
        thread_list = []
        
        for port in range(self.start_port, self.end_port + 1):
            thread = threading.Thread(target=self.scan_port, args=(port,))
            thread_list.append(thread)
            thread.start()
            
            if len(thread_list) >= threads:
                for t in thread_list:
                    t.join()
                thread_list = []
        
        for t in thread_list:
            t.join()
        
        print(f"\n[✓] Scan completed at {datetime.now()}")
        print(f"[✓] Found {len(self.open_ports)} open ports\n")
        
        if self.open_ports:
            print("Open Ports:")
            for port, service in sorted(self.open_ports):
                print(f"  {port}/tcp - {service}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Port Scanner Tool')
    parser.add_argument('host', help='Target host/IP')
    parser.add_argument('-s', '--start', type=int, default=1, help='Start port')
    parser.add_argument('-e', '--end', type=int, default=10000, help='End port')
    parser.add_argument('-t', '--threads', type=int, default=100, help='Number of threads')
    
    args = parser.parse_args()
    
    scanner = PortScanner(args.host, args.start, args.end)
    scanner.scan(args.threads)
