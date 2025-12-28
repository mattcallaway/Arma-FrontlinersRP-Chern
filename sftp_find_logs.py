import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

def list_deep(sftp, remote_path, max_depth=2, current_depth=0):
    if current_depth > max_depth:
        return
    try:
        for entry in sftp.listdir_attr(remote_path):
            print("  " * current_depth + entry.filename)
            mode = entry.st_mode
            if (mode & 0o40000) == 0o40000: # Directory
                if entry.filename not in ['.', '..']:
                    list_deep(sftp, remote_path + "/" + entry.filename, max_depth, current_depth + 1)
    except Exception as e:
        print(f"Error accessing {remote_path}: {e}")

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        print("Listing Profiles:")
        list_deep(sftp, f"{ROOT_DIR}/Profiles", max_depth=2)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
