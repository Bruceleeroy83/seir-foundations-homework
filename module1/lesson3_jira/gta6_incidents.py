#!/usr/bin/env python3
"""GTA6-themed incidents for the Balerica bank (Ben's class exercise).

Run:  python gta6_incidents.py --dry-run   (just shows them, no tickets)
      python gta6_incidents.py --send      (real Jira tickets + Slack alerts)

Each incident has a fixed ID, so running --send twice reuses the same
Jira tickets instead of making duplicates (incident.py's notebook).
"""
import argparse
import json

from incident import report_incident

INCIDENTS = [
    dict(incident_id='GTA6-BT-001', severity='CRITICAL',
         message='Vice City branch vault opened after hours: possible bank heist in progress',
         evidence='Vault door sensor OPEN at 03:12, no employee badge scan',
         recommendation='Lock down the vault API, page the on-call engineer, and check the camera logs.'),
    dict(incident_id='GTA6-BT-002', severity='ERROR',
         message='Leonida ATM network down: 40 ATMs not responding',
         evidence='Health checks failing for 5 minutes on the ATM gateway',
         recommendation='Restart the ATM gateway service and check the network link.'),
    dict(incident_id='GTA6-BT-003', severity='WARNING',
         message='Suspicious wire transfers: 12 large payments to the same offshore account in 10 minutes',
         evidence='Fraud score above threshold on 12 transactions',
         recommendation='Hold the transfers and ask the fraud team to review them.'),
    dict(incident_id='GTA6-BT-004', severity='INFO',
         message='Getaway car spotted in the bank parking lot: security team notified',
         evidence='Parking camera flagged a car idling for 30 minutes',
         recommendation='No action needed. Keep watching the cameras.'),
]


def main():
    parser = argparse.ArgumentParser(description='GTA6-themed Balerica incidents')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--dry-run', action='store_true', help='Show the incidents; no API calls')
    group.add_argument('--send', action='store_true', help='Create Jira tickets and send Slack alerts')
    args = parser.parse_args()

    for inc in INCIDENTS:
        if args.dry_run:
            print(f"[{inc['severity']}] {inc['incident_id']}: {inc['message']}")
            continue
        result = report_incident(agent='gta6_incidents.py', **inc)
        print(json.dumps(result, indent=2))
    if args.dry_run:
        print('Dry run only. Nothing sent. Use --send for real tickets.')


if __name__ == '__main__':
    main()
