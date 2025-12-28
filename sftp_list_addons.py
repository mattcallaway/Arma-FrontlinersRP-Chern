import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

def list_addons(sftp):
    try:
        print(f"Listing {ROOT_DIR}/addons:", flush=True)
        files = sftp.listdir(f"{ROOT_DIR}/addons")
        for f in files:
            print(f"  {f}", flush=True)
                
    except Exception as e:
        print(f"Error: {e}")

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        print(f"Connected to {HOST}")
        list_addons(sftp)
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
