import paramiko
import os
import sys

# Credentials
HOST = "216.173.113.253"
PORT = 8822
USER = "matthewc9"
PASS = "a8MnXZ-hR864r#"
ROOT_DIR = "216.173.113.253_2143"
REF_MOD_DIR = f"{ROOT_DIR}/Profiles/addons/ACECaptivesDev_65AD7C249E4ECDFB"

def inspect_mod(sftp):
    try:
        print(f"Downloading dev.gproj...", flush=True)
        sftp.get(f"{REF_MOD_DIR}/dev.gproj", "dev_Ref.gproj")
        with open("dev_Ref.gproj", "r") as f:
            print("--- dev.gproj Content ---")
            print(f.read())
            print("------------------------------")

    except Exception as e:
        print(f"Error: {e}")

def main():
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USER, password=PASS)
        sftp = paramiko.SFTPClient.from_transport(transport)
        print(f"Connected to {HOST}")
        inspect_mod(sftp)
        sftp.close()
    except Exception as e:
        print(f"Connection failed: {e}")
    finally:
        transport.close()

if __name__ == "__main__":
    main()
