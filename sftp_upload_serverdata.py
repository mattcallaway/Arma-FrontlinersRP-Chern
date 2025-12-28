import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

REMOTE_PATH = f"{ROOT_DIR}/addons/FrontlinersChernarusSurvival_ECC61978EDCC2B5A/ServerData.json"
LOCAL_PATH = "ServerData.json"

def upload_file(sftp):
    try:
        print(f"Uploading {LOCAL_PATH} -> {REMOTE_PATH}...", flush=True)
        sftp.put(LOCAL_PATH, REMOTE_PATH)
        print("  Success", flush=True)
    except Exception as e:
        print(f"  Error: {e}", flush=True)

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        upload_file(sftp)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
