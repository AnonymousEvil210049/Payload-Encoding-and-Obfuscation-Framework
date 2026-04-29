import argparse
import random


parser = argparse.ArgumentParser(description="Payload Obfuscation Module")
parser.add_argument("-p", "--payload", required=True, help="The raw payload string to obfuscate")
parser.add_argument("-m", "--method", required=True, choices=['reverse', 'junk'], help="The obfuscation method to use")

args = parser.parse_args()
payload = args.payload
method = args.method

print("\n--- Obfuscation Execution ---")
print(f"Original Payload: {payload}")
print(f"Selected Method:  {method.upper()}")
print("-" * 29)


if method == 'reverse':
   
    result = payload[::-1]
    print(f"Obfuscated Output: {result}\n")


elif method == 'junk':
    junk_chars = ['@', '#', '$', '%', '&', '*']
    result = ""
    
    
    for char in payload:
        random_junk = random.choice(junk_chars)
        result += char + random_junk
    
    
    result = result[:-1]
    print(f"Obfuscated Output: {result}\n")