# Lesson 4: VPC, "Draw the Map Before You Build the City" (Week 7)

**VPC CIDR:** `10.183.0.0/16` · **Region:** us-east-1 (us-east-1a, us-east-1b, us-east-1c)
**Design:** [network_architecture_BenTucker.txt](network_architecture_BenTucker.txt)

## EC2 lab: one server in each public subnet

Built in the console ("VPC and more": 3 AZs, 3 public + 6 private subnets, NAT = None, DNS hostnames on). Each server ran Amazon Linux 2023 (t3.micro) with `seir_ec2_userdata.sh` as User data, auto-assign public IP **enabled**, and a security group in my VPC allowing HTTP 80 and SSH 22 from **My IP** only.

| Instance | Date (local) | Time zone | AZ | Public subnet (from my design) | Private IPv4 | VPC ID | Instance ID | Public IPv4 DNS | Screenshot | Terminated? |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 2026-11-28 | America/Denver | us-east-1a | 10.183.1.0/24 | 10.183.1.15 | vpc-04286abde095d9cc3 | i-081bfaa1b0cf0ef5a | ec2-32-202-208-35.compute-1.amazonaws.com | [public_subnet_a.jpg](screenshots/public_subnet_a.jpg) | ✅ 2026-11-28 11:10 MST |
| B | 2026-11-28 | America/Denver | us-east-1b | 10.183.2.0/24 | 10.183.2.195 | vpc-04286abde095d9cc3 | i-06ee56af28849aef5 | ec2-52-70-134-143.compute-1.amazonaws.com | [public_subnet_b.jpg](screenshots/public_subnet_b.jpg) | ✅ 2026-11-28 11:10 MST |
| C | 2026-11-28 | America/Denver | us-east-1c | 10.183.3.0/24 | 10.183.3.48 | vpc-04286abde095d9cc3 | i-051c373aef84612ce | ec2-54-159-49-31.compute-1.amazonaws.com | [public_subnet_c.jpg](screenshots/public_subnet_c.jpg) | ✅ 2026-11-28 11:10 MST |

All three private IPs sit inside the matching public subnet of my design, and all three pages show the same VPC ID.

## Cleanup

| Check | Result |
|---|---|
| All 3 instances terminated | ✅ |
| Unattached EBS volumes | 0 ✅ |
| Elastic IPs | 0 ✅ |
| NAT gateways | 0 ✅ |
| VPC `balerica-vpc` deleted | ✅ (only my default VPC remains) |

## Evidence checklist

| Item | File | Done? |
|------|------|-------|
| Bahga section 2.6 | book pages 90–103 (Amazon VPC) | ✅ Yes |
| `RFC_1918_Explanation.md` | [Theo's page](https://github.com/BalericaAI/SEIR-Foundations/blob/main/module1/lesson4_vpc/RFC_1918_Explanation.md) | ✅ Yes |
| Maarek SAA Section 27 | `screenshots/Maarek_Section27_quiz.jpg` (23/23) | ✅ Yes |
| Subnet Mask - Explained video | [youtu.be/s_Ntt6eTn94](https://youtu.be/s_Ntt6eTn94) | ✅ Yes |
| Professor Messer Network+ 1.6 and 1.7 | [playlist](https://youtube.com/playlist?list=PLG49S3nxzAnl_tQe3kvnmeMid0mjF8Le8) | ✅ Yes |
| Network architecture | [network_architecture_BenTucker.txt](network_architecture_BenTucker.txt) | ✅ Yes |
| Class EC2 lab in my VPC: port 80, one per public subnet | [public_subnet_a.jpg](screenshots/public_subnet_a.jpg), [public_subnet_b.jpg](screenshots/public_subnet_b.jpg), [public_subnet_c.jpg](screenshots/public_subnet_c.jpg) | ✅ Yes |
| EC2 instance table (Section 5.4) | in this README (above) | ✅ Yes |
| Notes: how I put each EC2 in a different subnet | [lesson4_notes.md](lesson4_notes.md) | ✅ Yes |
| Cisco Binary Game | [binary_game_high_score.jpg](screenshots/binary_game_high_score.jpg) | ✅ Yes |
| Subnetting practice (20 questions) | [subnetting_practice_BenTucker.txt](subnetting_practice_BenTucker.txt) | ✅ Yes |

- **My binary game high score:** 1,750 (level 2)
- **Subnetting practice: how many I got right on the first try (out of 20), and the one that took me longest:** 14/20. The longest were Q18, Q19 and Q20, because they had so many steps and so much work to get to the right answer.
- **My VPC CIDR and region:** `10.183.0.0/16` in `us-east-1`
- **The hardest part of the design, in 2–3 sentences:** The hardest part was picking the numbers for my subnets. It was hard to keep track of all 9 subnets, to remember which number meant which tier, and to find every 20 to change to 183. I used a trick: the tens digit of the third number is the tier, and the ones digit is the AZ.

## Extra credit (BAM)

| Item | Requirement | Screenshot | Done? |
|------|-------------|------------|-------|
| BAM_7.1 | `check_my_vpc.py` checks my 9 subnets → PLAN OK; broke it on purpose (public-b = 10.183.1.0/24) and it printed OVERLAPS, then put it back; notes in `lesson4_notes.md` | [BAM_7.1.jpg](screenshots/BAM_7.1.jpg) | ✅ Yes |
| BAM_7.2 | Jira plan in `SEIR-Net_BenTucker` (key SNB): 1 epic, 3 stories, 14 tasks, all with story points (23 total); every item listed in `lesson4_notes.md` | [BAM_7.2a.jpg](screenshots/BAM_7.2a.jpg) · [BAM_7.2b.jpg](screenshots/BAM_7.2b.jpg) | ✅ Yes |
| BAM_7.3 | Change request **SNB-19** (label `change-request`, blocks SNB-5). Reviewed by classmate **T. Hasan Johnson**: he asked how private-subnet servers get updates with no NAT gateway; I answered in the comments; he wrote `APPROVED — T. Hasan Johnson — 12/22/2026` | [BAM_7.3a.jpg](screenshots/BAM_7.3a.jpg) · [BAM_7.3b.jpg](screenshots/BAM_7.3b.jpg) (also [BAM_7.3b_phone.png](screenshots/BAM_7.3b_phone.png), sent from my phone at work) | ✅ Yes |
| BAM_7.4 | Private tiers added to my Section 5 VPC; Resource map shows all 9 subnets; deleted afterwards | [BAM_7.4.jpg](screenshots/BAM_7.4.jpg) | ✅ Yes |
| BAM_7.5 | Teardown ticket **SNB-20** (label `teardown`, due Dec 22, 2026, 1 point): checked every AWS region on 2026-12-21 at 7:50 PM MT (0 non-default VPCs, 0 instances, 0 NAT gateways, 0 Elastic IPs), commented, moved to Done | [BAM_7.5.jpg](screenshots/BAM_7.5.jpg) | ✅ Yes |
| BAM_7.6 | `vpc_to_jira.py` made epic **SEIR-1** + 14 tasks (SEIR-2…SEIR-15) in `SEIR-NetCode_BenTucker`, run once; keys in `vpc-jira-import.json` | [BAM_7.6.jpg](screenshots/BAM_7.6.jpg) | ✅ Yes |
| BAM_7.7 | `readme.md` Steps 0–3 on my Mac: AWS CLI v2, caller identity (account hidden), Bash 5.3, `bash -n` → SYNTAX OK. Did **not** run the build | [BAM_7.7.jpg](screenshots/BAM_7.7.jpg) | ✅ Yes |
