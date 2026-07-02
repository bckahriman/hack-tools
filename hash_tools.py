#!/usr/bin/env python3

import hashlib
import argparse
import base64
import binascii

class HashTools:
    @staticmethod
    def md5(text):
        return hashlib.md5(text.encode()).hexdigest()
    
    @staticmethod
    def sha1(text):
        return hashlib.sha1(text.encode()).hexdigest()
    
    @staticmethod
    def sha256(text):
        return hashlib.sha256(text.encode()).hexdigest()
    
    @staticmethod
    def sha512(text):
        return hashlib.sha512(text.encode()).hexdigest()
    
    @staticmethod
    def blake2b(text):
        return hashlib.blake2b(text.encode()).hexdigest()
    
    @staticmethod
    def base64_encode(text):
        return base64.b64encode(text.encode()).decode()
    
    @staticmethod
    def base64_decode(text):
        try:
            return base64.b64decode(text).decode()
        except:
            return "[-] Invalid base64"
    
    @staticmethod
    def hex_encode(text):
        return binascii.hexlify(text.encode()).decode()
    
    @staticmethod
    def hex_decode(text):
        try:
            return binascii.unhexlify(text).decode()
        except:
            return "[-] Invalid hex"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Hash Generator Tool')
    parser.add_argument('text', help='Text to hash')
    parser.add_argument('-a', '--algorithm', choices=['md5', 'sha1', 'sha256', 'sha512', 'blake2b', 'base64', 'hex'], 
                       default='sha256', help='Hash algorithm')
    parser.add_argument('-f', '--file', help='Hash a file instead')
    
    args = parser.parse_args()
    
    tools = HashTools()
    
    if args.file:
        try:
            with open(args.file, 'rb') as f:
                data = f.read()
                if args.algorithm == 'md5':
                    print(f"[+] MD5: {hashlib.md5(data).hexdigest()}")
                elif args.algorithm == 'sha1':
                    print(f"[+] SHA1: {hashlib.sha1(data).hexdigest()}")
                elif args.algorithm == 'sha256':
                    print(f"[+] SHA256: {hashlib.sha256(data).hexdigest()}")
                elif args.algorithm == 'sha512':
                    print(f"[+] SHA512: {hashlib.sha512(data).hexdigest()}")
        except Exception as e:
            print(f"[-] Error: {e}")
    else:
        text = args.text
        print(f"\n[*] Input: {text}\n")
        
        if args.algorithm == 'md5':
            print(f"[+] MD5: {tools.md5(text)}")
        elif args.algorithm == 'sha1':
            print(f"[+] SHA1: {tools.sha1(text)}")
        elif args.algorithm == 'sha256':
            print(f"[+] SHA256: {tools.sha256(text)}")
        elif args.algorithm == 'sha512':
            print(f"[+] SHA512: {tools.sha512(text)}")
        elif args.algorithm == 'blake2b':
            print(f"[+] BLAKE2b: {tools.blake2b(text)}")
        elif args.algorithm == 'base64':
            print(f"[+] Base64 Encoded: {tools.base64_encode(text)}")
        elif args.algorithm == 'hex':
            print(f"[+] Hex Encoded: {tools.hex_encode(text)}")
