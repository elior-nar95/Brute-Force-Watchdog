# Brute-Force Watchdog (IPS)

## Overview
A real-time Intrusion Prevention System (IPS) that monitors server access logs to detect and block Brute-Force attacks.

## Features
* **Log Monitoring:** Continuously scans `server_access.log` for failed login attempts.
* **Threshold-based Blocking:** Automatically identifies IPs with more than 3 failed attempts.
* **Automated Blacklist:** Appends malicious IPs to a `blocked_ips.txt` file for firewall integration.

## How it works
The script runs in an infinite loop, analyzing the logs every 10 seconds. It uses a risk-scoring approach to distinguish between human error and automated attacks.

## How to run
`python3 defender.py`