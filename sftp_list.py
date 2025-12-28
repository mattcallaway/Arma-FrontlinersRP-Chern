import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"

def list_files(sftp, remote_path, indent=0):
    try:
        for entry in sftp.listdir_attr(remote_path):
            print("  " * indent + entry.filename)
            # Check if directory
            mode = entry.st_mode
            if (mode & 0o40000) == 0o40000: # Directory
                 if entry.filename not in ['.', '..']:
                    try:
                        list_files(sftp, remote_path + "/" + entry.filename, indent + 1)
                    except Exception as e:
                        print("  " * (indent + 1) + f"[Error accessing dir: {e}]")
    except Exception as e:
        print(f"Error listing {remote_path}: {e}")

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST} as {USER}")
        print("Listing files:")
        list_files(sftp, ".")
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
