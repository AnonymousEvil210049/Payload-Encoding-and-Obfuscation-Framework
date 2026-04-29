import base64
import codecs
import argparse
import itertools

class PayloadEncoder:
    """Handles the encoding and obfuscation of raw payloads."""

    @staticmethod
    def base64_encode(payload: str) -> str:
        """Encodes a string payload into Base64."""
        encoded_bytes = base64.b64encode(payload.encode('utf-8'))
        return encoded_bytes.decode('utf-8')

    @staticmethod
    def rot13_encode(payload: str) -> str:
        """Encodes a string payload using ROT13 substitution."""
        return codecs.encode(payload, 'rot_13')

    @staticmethod
    def xor_encode(payload: str, key: str) -> str:
        """
        Encodes a string payload using XOR encryption with a given key.
        Outputs the result as a hex string to prevent non-printable character issues.
        """
        if not key:
            raise ValueError("XOR encoding requires a key.")
        
        encoded_chars = []
        
        for p_char, k_char in zip(payload, itertools.cycle(key)):
            xor_val = ord(p_char) ^ ord(k_char)
            
            encoded_chars.append(f"{xor_val:02x}")
            
        return "".join(encoded_chars)

def main():
    parser = argparse.ArgumentParser(description="Payload Encoding and Obfuscation Framework - Encoding Module")
    parser.add_argument("-p", "--payload", required=True, help="The raw payload string to encode")
    parser.add_argument("-m", "--method", required=True, choices=['base64', 'rot13', 'xor'], help="The encoding method to use")
    parser.add_argument("-k", "--key", help="The encryption key (Required for XOR encoding)")

    args = parser.parse_args()

    encoder = PayloadEncoder()
    print("\n--- Encoding Execution ---")
    print(f"Original Payload: {args.payload}")
    print(f"Selected Method:  {args.method.upper()}")

    try:
        if args.method == 'base64':
            result = encoder.base64_encode(args.payload)
        elif args.method == 'rot13':
            result = encoder.rot13_encode(args.payload)
        elif args.method == 'xor':
            if not args.key:
                print("[!] Error: XOR encoding requires a key. Use -k or --key.")
                return
            print(f"XOR Key:          {args.key}")
            result = encoder.xor_encode(args.payload, args.key)
        
        print("-" * 26)
        print(f"Encoded Output:   {result}\n")
    except Exception as e:
        print(f"[!] An error occurred: {e}")

if __name__ == "__main__":
    main()