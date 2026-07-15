# UAV Cybersecurity: MAVLink Packet Injection Attack and HMAC-SHA256 Defense

This repository demonstrates a simulated Man-in-the-Middle (MitM) Packet Injection attack on the MAVLink v2 protocol. It implements a lightweight cryptographic defense using HMAC-SHA256 signatures to ensure message integrity and authenticity.

---

## Project Structure

```text
├── drone_hack.py                    # Attack simulation script (Exploit PoC)
├── secure_drone.py                  # Cryptographic defense simulation (HMAC)
├── uav_attack_traffic_cleaned.pcap  # Cleaned Wireshark forensic network capture
└── images/                          # Visual analysis and lab screenshots
    ├── image_0.png                  # Lab cover image
    ├── Slayt1_GPS_Leak.png          # GPS leak evidence
    ├── Slayt2_Attack.png            # Successful attack log
    ├── Slayt3_Wireshark.png         # Wireshark packet analysis
    └── Slayt4_Defense.png           # HMAC alert and dropped packet log

    Executive Summary and Threat Model

Standard MAVLink telemetry is unencrypted.
It lacks built-in sender verification.
Therefore, UAVs are vulnerable to spoofing attacks.

This project simulates two stages:

    The Attack: An attacker sniffs telemetry and injects a rogue LAND command. This takes unauthorized control of the UAV.

    The Defense: An HMAC-SHA256 authentication layer is introduced between the GCS and the UAV. This rejects modified packets without introducing latency.

Step-by-Step Technical Breakdown
1. Confidentiality Breach (Unencrypted GPS Leak)

The default MAVLink protocol transmits data in plain text over UDP.
An attacker sniffing the network can read GPS coordinates in real-time.
2. The Attack (Spoofed LAND Command)

There is no cryptographic authentication.
An attacker injects a spoofed SET_MODE command (Custom Mode 9 for ArduCopter).
This triggers an immediate LAND. The drone accepts it and disarms.
3. Forensic Network Analysis (PCAP Proof)

Analyzing the network capture confirms the injection.
We can isolate malicious frames from the unauthorized host IP 172.20.10.2.
This host forces the unauthorized LAND instruction.
4. The Mitigation (HMAC-SHA256 Authentication)

Latency is critical in aviation. Full encryption adds heavy overhead.
Instead, we implement integrity checking via HMAC-SHA256:

    Symmetric Key: GCS and UAV share a pre-shared key.

    Signature Verification: For every command, the sender computes the hash.

    Tamper Detection: If an attacker changes the instruction, the signatures mismatch. The UAV drops the payload immediately.

Setup and Reproduction
Prerequisites

Install the required library using python:
Bash

pip install pymavlink

Security Configuration Note

Never hardcode real production keys in public repositories.
Configure your shared key in secure_drone.py before testing:
Python

# Set your local testing key here
SHARED_SECRET_KEY = b"YourLocalTestingSecretKey123"

Running the Defense Simulation

Run the secure drone simulation to verify the defense:
Bash

python3 secure_drone.py

Disclaimer

This project is for educational and authorized research purposes only.
Testing or packet injection without permission is strictly illegal.
