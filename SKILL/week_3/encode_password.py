import urllib.parse
import sys

def encode_password(password: str) -> str:
    return urllib.parse.quote_plus(password)

if __name__ == "__main__":
    pwd = input("Enter password to encode: ") if len(sys.argv) < 2 else sys.argv[1]
    encoded = encode_password(pwd)
    print("URL Encoded password:", encoded)
