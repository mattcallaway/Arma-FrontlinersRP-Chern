import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

OLD_PATH = f"{ROOT_DIR}/addons/ChernMod"
# Removing spaces for folder name safety, though logs show some have no spaces.
# Convention: Name_ID
NEW_PATH = f"{ROOT_DIR}/addons/FrontlinersChernarusSurvival_ECC61978EDCC2B5A"

def rename_folder(sftp):
    try:
        print(f"Renaming {OLD_PATH} -> {NEW_PATH}...", flush=True)
        sftp.rename(OLD_PATH, NEW_PATH)
        print("  Success", flush=True)
    except IOError as e:
        print(f"  Error (IO): {e}", flush=True)
    except Exception as e:
        print(f"  Error: {e}", flush=True)

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        rename_folder(sftp)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
