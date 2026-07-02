#!/usr/bin/env python3

import argparse

class WordlistGenerator:
    def __init__(self, base_word):
        self.base_word = base_word

    def generate_basic(self, output=None):
        print(f"\n[*] Generating basic variations for: {self.base_word}\n")
        variations = [self.base_word]
        
        for i in range(100):
            variations.append(self.base_word + str(i))
        
        variations.append(self.base_word + "!")
        variations.append(self.base_word.upper())
        variations.append(self.base_word.capitalize())
        
        print(f"[+] Generated {len(variations)} variations\n")
        
        if output:
            with open(output, 'w') as f:
                f.write('\n'.join(variations))
            print(f"[✓] Saved to {output}\n")
        else:
            for word in variations[:20]:
                print(f"  {word}")
            print(f"  ... and {len(variations) - 20} more\n")

    def generate_advanced(self, output=None):
        print(f"\n[*] Generating advanced variations for: {self.base_word}\n")
        variations = set()
        
        variations.add(self.base_word)
        variations.add(self.base_word.upper())
        variations.add(self.base_word.capitalize())
        variations.add(self.base_word.lower())
        
        for i in range(999):
            variations.add(self.base_word + str(i))
            variations.add(str(i) + self.base_word)
        
        special_chars = ['!', '@', '#', '$', '%', '^', '&', '*']
        for char in special_chars:
            variations.add(self.base_word + char)
            variations.add(char + self.base_word)
        
        leet_map = {'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '5', 't': '7'}
        leet_word = self.base_word.lower()
        for k, v in leet_map.items():
            leet_word = leet_word.replace(k, v)
        variations.add(leet_word)
        
        print(f"[+] Generated {len(variations)} variations\n")
        
        if output:
            with open(output, 'w') as f:
                f.write('\n'.join(sorted(variations)))
            print(f"[✓] Saved to {output}\n")
        else:
            for i, word in enumerate(sorted(variations)):
                if i >= 30:
                    print(f"  ... and {len(variations) - 30} more\n")
                    break
                print(f"  {word}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Wordlist Generator Tool')
    parser.add_argument('word', help='Base word')
    parser.add_argument('-m', '--mode', choices=['basic', 'advanced'], default='basic', help='Generation mode')
    parser.add_argument('-o', '--output', help='Output file')
    
    args = parser.parse_args()
    
    generator = WordlistGenerator(args.word)
    
    if args.mode == 'basic':
        generator.generate_basic(args.output)
    elif args.mode == 'advanced':
        generator.generate_advanced(args.output)
