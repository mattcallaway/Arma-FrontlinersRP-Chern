import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

FILES_TO_DOWNLOAD = [
    f"{ROOT_DIR}/addons/ChernMod/mod.info",
]

# function to list logs directories if they exist
def list_logs(sftp):
    search_paths = [
        f"{ROOT_DIR}",
        f"{ROOT_DIR}/Profiles",
        f"{ROOT_DIR}/logs"
    ]
    print("Searching for log files...")
    for path in search_paths:
        try:
             files = sftp.listdir(path)
             for f in files:
                if f.endswith(".log") or f.endswith(".txt"):
                    print(f"Found log: {path}/{f}")
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error accessing {path}: {e}")

def download_info(sftp):
    for remote_path in FILES_TO_DOWNLOAD:
        local_path = remote_path.replace(ROOT_DIR + "/", "")
        local_dir = os.path.dirname(local_path)
        
        if local_dir and not os.path.exists(local_dir):
            os.makedirs(local_dir)
            
        print(f"Downloading {remote_path} -> {local_path}...", flush=True)
        try:
            sftp.get(remote_path, local_path)
            print("  Success", flush=True)
        except Exception as e:
            print(f"  Error: {e}", flush=True)

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        
        print(f"Connected to {HOST}")
        download_info(sftp)
        list_logs(sftp)
        
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
