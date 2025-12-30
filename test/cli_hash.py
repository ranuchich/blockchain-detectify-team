import sys
from hash_utils import sha256_hex, identity_fingerprint

USAGE = """Usage:
python cli_hash.py text "Hello Blockchain"
python cli_hash.py id   --name "Mr. Sao" --nid "KH-123456"
"""

def main():
    if len(sys.argv) < 3:
        print(USAGE)
        sys.exit(1)

    mode = sys.argv[1]

    if mode == "text":
        # Example: python cli_hash.py text "Hello"
        text_input = " ".join(sys.argv[2:])
        print("Input:", text_input)
        print("SHA-256:", sha256_hex(text_input))
    elif mode == "id":
        # Example: python cli_hash.py id --name "Mr. Sao" --nid "KH-123"
        args = sys.argv[2:]
        try:
            name_index = args.index("--name") + 1
            nid_index = args.index("--nid") + 1
            name = args[name_index]
            nid = args[nid_index]
        except Exception:
            print(USAGE)
            sys.exit(1)
        print("Name:", name)
        print("NID:", nid)
        print("Fingerprint:", identity_fingerprint(name, nid))
    else:
        print(USAGE)
        sys.exit(1)

if __name__ == "__main__":
    main()