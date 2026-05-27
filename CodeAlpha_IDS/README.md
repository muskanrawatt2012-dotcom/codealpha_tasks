# CodeAlpha - Lightweight IDS
An automated Intrusion Detection System built to sniff the loopback interface and raise instant alerts upon detecting heavy traffic volume.
## Implementation Details
- Inspects local loopback traffic stream.
- Triggers a system alert if ICMP packet flow crosses threshold limits.
- Protects local infrastructure against potential denial-of-service simulations.
## Execution
```bash
sudo python3 ids.py
```
