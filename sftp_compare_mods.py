import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

TARGET_MOD = f"{ROOT_DIR}/addons/FrontlinersChernarusSurvival_ECC61978EDCC2B5A"
REF_MOD = f"{ROOT_DIR}/addons/ACECaptivesDev_65AD7C249E4ECDFB"

def list_files(sftp, remote_path):
    print(f"Listing {remote_path}:", flush=True)
    try:
        for entry in sftp.listdir_attr(remote_path):
            print(f"  {entry.filename}", flush=True)
    except Exception as e:
        print(f"  Error: {e}", flush=True)

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        list_files(sftp, TARGET_MOD)
        print("-" * 20)
        list_files(sftp, REF_MOD)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
