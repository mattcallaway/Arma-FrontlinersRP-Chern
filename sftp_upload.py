import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

FILES_TO_UPLOAD = [
    (f"Configs/Server.json", f"{ROOT_DIR}/Configs/Server.json"),
    (f"addons/ChernMod/mod.info", f"{ROOT_DIR}/addons/ChernMod/mod.info")
]

def upload_files(sftp):
    for local_path, remote_path in FILES_TO_UPLOAD:
        print(f"Uploading {local_path} -> {remote_path}...", flush=True)
        try:
            sftp.put(local_path, remote_path)
            print("  Success", flush=True)
        except Exception as e:
            print(f"  Error: {e}", flush=True)

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        upload_files(sftp)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
