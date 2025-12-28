import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"
REF_PAK = f"{ROOT_DIR}/Profiles/addons/ACECaptivesDev_65AD7C249E4ECDFB/data.pak"

def check_header(sftp):
    try:
        print(f"Reading header of {REF_PAK}...", flush=True)
        with sftp.open(REF_PAK, "rb") as f:
            header = f.read(4)
            print(f"Header bytes: {header}", flush=True)
            if header == b'PK\x03\x04':
                print("Confirmed: File is a ZIP archive.", flush=True)
            else:
                print(f"Confirmed: File is NOT a standard ZIP. (Magic: {header.hex()})", flush=True)
    except Exception as e:
        print(f"Error: {e}")

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        check_header(sftp)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
