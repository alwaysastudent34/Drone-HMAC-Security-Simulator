#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
================================================================================
UAV CRYPTOGRAPHIC DEFENSE SIMULATION (HMAC-SHA256)
================================================================================
This script demonstrates how cryptographically signed MAVLink telemetry 
prevents packet injection/spoofing attacks without introducing heavy latency.
"""

from pymavlink import mavutil
import hashlib
import hmac
import time

# WARNING: Never hardcode real secret keys in production!
# For public GitHub, we use a placeholder. Both GCS and UAV must share this.
SHARED_SECRET_KEY = b"YOUR_SHARED_SECRET_KEY_PLACEHOLDER"

print("--- SECURE UAV GROUND STATION STARTED ---")
print("Establishing secure connection...")

# Connect to the drone simulator on local port
master = mavutil.mavlink_connection('udpin:0.0.0.0:14550')

def calculate_hmac(data):
    """Calculates SHA256 HMAC for the given data using the shared secret key"""
    return hmac.new(SHARED_SECRET_KEY, data, hashlib.sha256).hexdigest()

# Wait for the drone's heartbeat
print("Waiting for secure heartbeat...")
master.wait_heartbeat()
print("Secure channel established with the UAV!")

time.sleep(1)

# 1. GCS prepares a legitimate command (e.g., GUIDED)
command_data = b"SET_MODE_GUIDED"
signature = calculate_hmac(command_data)

print(f"\n[SENDING COMMAND] Original Data: {command_data.decode()}")
print(f"[SIGNATURE CREATED] HMAC-SHA256: {signature}")

# 2. SIMULATION: A hacker intercepts the packet in transit and modifies the payload!
# The hacker changes the instruction from 'GUIDED' to 'LAND', but cannot forge the signature.
received_data = b"SET_MODE_LAND"  # Packet modified in transit
received_signature = signature    # Original signature attached

# 3. Drone Side Verification
print("\n--- Drone Side Verification ---")
print(f"[RECEIVED] Data: {received_data.decode()}")
print(f"[RECEIVED] Signature: {received_signature}")

# Recalculate signature with received data
expected_signature = calculate_hmac(received_data)

if hmac.compare_digest(received_signature, expected_signature):
    print("[VERIFICATION SUCCESS] Signature is valid! Executing command...")
else:
    # Since received_data (LAND) doesn't match original signature, it drops it!
    print("[SECURITY ALERT] Invalid signature! Packet has been spoofed or modified. Dropping packet!")
