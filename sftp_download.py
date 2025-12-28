import paramiko
import os
import sys
import socket

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"

FILES_TO_DOWNLOAD = [
    f"{ROOT_DIR}/Configs/Server.json",
    f"{ROOT_DIR}/battleye/BEServer_x64.cfg",
    f"{ROOT_DIR}/addons/ChernMod/Missions/FrontlinersChernarusSurvival.conf"
]

def download_files(sftp):
    for remote_path in FILES_TO_DOWNLOAD:
        local_path = remote_path.replace(ROOT_DIR + "/", "")
        local_dir = os.path.dirname(local_path)
        
        if local_dir and not os.path.exists(local_dir):
            os.makedirs(local_dir)
            
        print(f"Downloading {remote_path} -> {local_path}...", flush=True)
        try:
            sftp.get(remote_path, local_path)
            print("  Success", flush=True)
        except FileNotFoundError:
            print("  File not found on server", flush=True)
        except Exception as e:
            print(f"  Error: {e}", flush=True)

def main():
    print(f"Resolving {HOST}...", flush=True)
    try:
        sock = socket.create_connection((HOST, PORT), timeout=10)
        print("TCP Connected.", flush=True)
    except Exception as e:
        print(f"TCP Connection failed: {e}", flush=True)
        return

    try:
        t = paramiko.Transport(sock)
        try:
            print("Authenticating...", flush=True)
            t.connect(username=USER, password=PASS)
            print("Authenticated.", flush=True)
            
            sftp = paramiko.SFTPClient.from_transport(t)
            print("SFTP Client opened.", flush=True)
            
            download_files(sftp)
            
            sftp.close()
        except Exception as e:
             print(f"SSH/SFTP Error: {e}", flush=True)
        finally:
            t.close()
            
    except Exception as e:
        print(f"Transport Error: {e}", flush=True)
    finally:
        sock.close()

if __name__ == "__main__":
    main()
