# Lesson 3: Jira, "A Day in My Shoes"

**Space:** SEIR-Saga_BenTucker · **Key:** SSB · **Template:** Scrum (team-managed) · **Estimation:** Story points

One normal workday, from my 6 AM alarm to lights out at 10 PM, broken into 1 epic, 8 stories, and 26 tasks. Every story and task has Parent = SSB-1, a story point estimate, and a 2-sentence description.

## Evidence table

| Key | Type | Summary | Story points |
|---|---|---|---|
| SSB-1 | Epic | A day in my shoes | — |
| SSB-2 | Story | Morning routine | 3 |
| SSB-3 | Task | [Morning] Turn off alarm | 1 |
| SSB-4 | Story | Commute | 5 |
| SSB-5 | Story | Help customers | 5 |
| SSB-6 | Story | Deliveries | 5 |
| SSB-7 | Story | Meals | 2 |
| SSB-8 | Story | Close the shop | 2 |
| SSB-9 | Story | Evening | 5 |
| SSB-10 | Story | Bedtime | 2 |
| SSB-11 | Task | [Morning] Hit snooze | 1 |
| SSB-12 | Task | [Morning] Use bathroom | 1 |
| SSB-13 | Task | [Morning] Brush teeth | 1 |
| SSB-14 | Task | [Morning] Make coffee | 1 |
| SSB-15 | Task | [Morning] Check phone | 1 |
| SSB-16 | Task | [Commute] Get on I-70 West | 1 |
| SSB-17 | Task | [Commute] Drive to work | 3 |
| SSB-18 | Task | [Commute] Drive home on I-70 East | 5 |
| SSB-19 | Task | [Work] Clock in and check what's first | 1 |
| SSB-20 | Task | [Work] Help customers | 5 |
| SSB-21 | Task | [Delivery] Load the delivery | 2 |
| SSB-22 | Task | [Delivery] Drive to a close customer | 3 |
| SSB-23 | Task | [Delivery] Drive to a town an hour away | 5 |
| SSB-24 | Task | [Delivery] Drop off and get it signed | 1 |
| SSB-25 | Task | [Meals] Grab lunch on the go | 1 |
| SSB-26 | Task | [Meals] Make or pick up dinner | 2 |
| SSB-27 | Task | [Closing] Lock all doors | 1 |
| SSB-28 | Task | [Closing] Lock all gates | 1 |
| SSB-29 | Task | [Closing] Turn on the alarm | 1 |
| SSB-30 | Task | [Evening] Take a shower | 2 |
| SSB-31 | Task | [Evening] Take the dog out | 1 |
| SSB-32 | Task | [Evening] Class or homework | 5 |
| SSB-33 | Task | [Bedtime] Brush teeth | 1 |
| SSB-34 | Task | [Bedtime] Set the 6 AM alarm | 1 |
| SSB-35 | Task | [Bedtime] Lights out by 10 PM | 1 |

## Totals

| Type | Count | Story points |
|---|---|---|
| Epic | 1 | — (epics don't get points) |
| Story | 8 | 29 |
| Task | 26 | 49 |
| **Total** | **35** | **78** |

## My biggest task

My biggest task is work: helping customers and doing deliveries, such as making a delivery an hour or more away, which does happen some days. I gave these 5 points each because they are bigger tasks than just waking up and going to work. I would consider a task like driving to work to be three points.

## Screenshots

| File | Shows |
|---|---|
| [jira_estimation_on.jpg](screenshots/jira_estimation_on.jpg) | Space settings → Features: Sprints ON, Estimation ON, Story points selected |
| [jira_epic.jpg](screenshots/jira_epic.jpg) | Epic SSB-1 with its child items and their story points |
| [jira_story.jpg](screenshots/jira_story.jpg) | Story SSB-2: Parent, description, Story point estimate |
| [jira_task.jpg](screenshots/jira_task.jpg) | Task SSB-20: Parent, description, Story point estimate |
| [jira_backlog.jpg](screenshots/jira_backlog.jpg) | Backlog with all items and points (78 total) |

---

# Week 6: Jira + Slack incident integration (`incident.py`)

**Server:** EC2 t3.micro launched from my `bank-with-jira` AMI · **Jira project:** BAI · **Slack channel:** #balerica-alerts
**Saved as:** private AMI `bank-with-incident-1123`, then the instance was terminated.

When something breaks, `report_incident()` creates the **Jira ticket first**, then sends a **Slack alert with the Jira link**. It remembers each incident ID in `data/incident_state.db`, so the same incident never makes a duplicate ticket.

## Results

| Test | Command | Result |
|---|---|---|
| Theo's built-in test | `python3 incident.py --test` | **BAI-28** created, `slack_status: sent` |
| Run it twice | `python3 my_first_incident.py` ×2 | 1st: **BAI-29** created (`True`, `sent`) · 2nd: same BAI-29 (`False`, `already_sent`) |
| ⭐ GTA 6 incidents | `python3 gta6_incidents.py --send` | **BAI-30 to BAI-33** created, all `sent` |

## ⭐ Advanced: GTA 6 themed incidents ([gta6_incidents.py](gta6_incidents.py))

| ID | Severity | Incident | Jira |
|---|---|---|---|
| GTA6-BT-001 | CRITICAL | Vice City branch vault opened after hours: possible bank heist in progress | BAI-30 |
| GTA6-BT-002 | ERROR | Leonida ATM network down: 40 ATMs not responding | BAI-31 |
| GTA6-BT-003 | WARNING | Suspicious wire transfers: 12 large payments to the same offshore account in 10 minutes | BAI-32 |
| GTA6-BT-004 | INFO | Getaway car spotted in the bank parking lot: security team notified | BAI-33 |

`--dry-run` prints the plan and sends nothing; `--send` makes the real tickets and alerts.

## Screenshots

| File | Shows |
|---|---|
| [incident_test.png](screenshots/incident_test.png) | ID line (user, time, instance ID) + `incident.py --test` → BAI-28 sent |
| [incident_slack_alert.png](screenshots/incident_slack_alert.png) | Slack alert with the clickable BAI-28 Jira link |
| [incident_run_twice.png](screenshots/incident_run_twice.png) | Same incident ID twice: created, then reused (no duplicate) |
| [gta6_terminal.png](screenshots/gta6_terminal.png) | GTA 6 dry run + send → BAI-30 to BAI-33 |
| [gta6_slack_1.png](screenshots/gta6_slack_1.png) | Slack: BAI-29 alert + first GTA 6 alerts |
| [gta6_slack_2.png](screenshots/gta6_slack_2.png) | Slack: all 4 GTA 6 alerts with Jira links |
