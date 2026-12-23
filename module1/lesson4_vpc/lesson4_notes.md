# Lesson 4 notes

## How I put each EC2 in a different public subnet
*(at least 5 sentences, in my own words)*

1. When I launched each server, I clicked Edit in Network settings and picked my VPC, balerica-vpc-vpc (10.183.0.0/16), instead of the default VPC.
2. For server A I picked the subnet public1-us-east-1a (10.183.1.0/24), for B public2-us-east-1b (10.183.2.0/24), and for C public3-us-east-1c (10.183.3.0/24), so each server was in a different Availability Zone (AZ).
3. I set Auto-assign public IP to Enable, because public subnets made by the VPC wizard have it turned off, and without a public IP nobody could reach the web page.
4. Every server used the security group balerica-web-sg, which allows HTTP (port 80) and SSH (port 22) only from My IP. On server B, AWS gave it the default security group by mistake, so it was swapped to balerica-web-sg.
5. I checked each web page: the private IP was 10.183.1.15 on A, 10.183.2.195 on B, and 10.183.3.48 on C, which matches the public subnets in my design, and all three showed the same VPC ID, vpc-04286abde095d9cc3.
6. Before the page would load, my public subnets needed a route table with 0.0.0.0/0 going to the Internet Gateway, and I turned on DNS hostnames in the VPC so each server got a Public IPv4 DNS name.

## BAM
- BAM_7.4: Resource map with all 9 subnets (10.183.0.0/16), then everything deleted. Instances from the lab: i-081bfaa1b0cf0ef5a (a), i-06ee56af28849aef5 (b), i-051c373aef84612ce (c).
- BAM_7.1: I broke it on purpose by changing public-b to 10.183.1.0/24. The script printed:
  `public-a 10.183.1.0/24 OVERLAPS public-b 10.183.1.0/24`
  - My hand math did match the script: the mask is 255.255.255.0, and 256 - 5 = 251 usable.
  - Two subnets can't have the same addresses because the router wouldn't know which subnet to send it to.

## BAM_7.2: Jira items

| Key | Type | Summary | Story points |
|---|---|---|---|
| SNB-1 | Epic | Build us-east-1 VPC (10.183.0.0/16) | — |
| SNB-2 | Story | As the public tier, I need 3 public subnets in 3 AZs so people can reach my web servers | 3 |
| SNB-3 | Story | As the app tier, I need 3 private subnets in 3 AZs so my app keeps working if one AZ goes down | 3 |
| SNB-4 | Story | As the database tier, I need 3 private subnets in 3 AZs so my customer data stays safe | 3 |
| SNB-5 | Task | [Shared] VPC balerica-vpc — 10.183.0.0/16 | 1 |
| SNB-6 | Task | [Shared] IGW balerica-igw — attached to balerica-vpc | 1 |
| SNB-7 | Task | [Public] Route table balerica-public-rt — 0.0.0.0/0 to IGW | 1 |
| SNB-8 | Task | [Private1] Route table balerica-private1-rt — local route only | 1 |
| SNB-9 | Task | [Private2] Route table balerica-private2-rt — local route only | 1 |
| SNB-10 | Task | [Public] Subnet balerica-public-a — 10.183.1.0/24 — us-east-1a | 1 |
| SNB-11 | Task | [Public] Subnet balerica-public-b — 10.183.2.0/24 — us-east-1b | 1 |
| SNB-12 | Task | [Public] Subnet balerica-public-c — 10.183.3.0/24 — us-east-1c | 1 |
| SNB-13 | Task | [Private1] Subnet balerica-private1-a — 10.183.11.0/24 — us-east-1a | 1 |
| SNB-14 | Task | [Private1] Subnet balerica-private1-b — 10.183.12.0/24 — us-east-1b | 1 |
| SNB-15 | Task | [Private1] Subnet balerica-private1-c — 10.183.13.0/24 — us-east-1c | 1 |
| SNB-16 | Task | [Private2] Subnet balerica-private2-a — 10.183.21.0/24 — us-east-1a | 1 |
| SNB-17 | Task | [Private2] Subnet balerica-private2-b — 10.183.22.0/24 — us-east-1b | 1 |
| SNB-18 | Task | [Private2] Subnet balerica-private2-c — 10.183.23.0/24 — us-east-1c | 1 |
| SNB-19 | Task | CR: Build us-east-1 VPC 10.183.0.0/16 | 2 |
| SNB-20 | Task | Teardown: no lab VPCs left in my AWS account | 1 |

**Space name:** SEIR-Net_BenTucker · **Key:** SNB

## BAM_7.3: Change request

- **My CR:** SNB-19 (`CR: Build us-east-1 VPC 10.183.0.0/16`), label `change-request`, **blocks SNB-5**
- **Reviewer:** T. Hasan Johnson (my spotter Richie was not available, so I asked another classmate)
- **His question:** My design has six private subnets but no NAT gateway. How would EC2 instances in those private subnets reach the internet to download software or security updates without being publicly accessible?
- **My answer:** As designed, they can't reach the internet. I left out the NAT gateway on purpose, because this is a short lab and NAT charges by the hour. If the private servers needed updates, I'd put a NAT gateway with an Elastic IP in a public subnet, then add a `0.0.0.0/0` route to it in the private route tables. The servers could then start connections out, but nobody on the internet could start a connection in. I'd also update my cost section, and my rollback to delete the NAT gateway and release the Elastic IP.
- **Result:** `APPROVED — T. Hasan Johnson — 12/22/2026` (in the SNB-19 comments)
- **The CR I reviewed:** *(Hasan's CR key, and the question I asked)*

## BAM_7.6: Plan as code (vpc_to_jira.py)

- **Space:** `SEIR-NetCode_BenTucker`, key **SEIR**. Ran `--dry-run`, then `--verify`, then the real run **once** (12/20, 9:18 PM MT). It made **SEIR-1** (epic) + **SEIR-2 to SEIR-15** (14 tasks) in 14 seconds. Keys saved in `vpc-jira-import.json`.
- **Typed vs. script (SNB-10 vs. SEIR-7, public-a):** The script's ticket is more accurate on the **math** (mask, total, usable, range), because code worked it out from my plan, so there are no typos. Mine is more complete, because it has the **AZ** and the **route table** name (and story points), which the script doesn't know.
- **Where to add AZs:** in the function **`build_items`**. It's the one that writes each subnet ticket.
- **Why save the file after every ticket:** if the script **crashes** halfway, the file already shows **how far it got**, so I don't make **duplicates** when I run it again.

## BAM_7.7: Runbook Steps 0–3

- **My row of the Step 0 table:** Mac (macOS). I used VS Code's terminal, in my `~/seir-lab4-vpc` folder.
- **Problem I hit:** `aws sts get-caller-identity` got stuck on **(END)**. It opened the answer in a viewer and waited.
- **How I fixed it:** I pressed **q** to close the viewer. Then I ran it again with `--no-cli-pager`, so the answer printed straight into the terminal and showed up in my screenshot.
- Result: AWS CLI v2 (2.43.7), my IAM user AWSCLI-Admin, Bash 5.3, and `SYNTAX OK`. I did **not** run `create_balerica_vpc.sh`. We run that together next lab.
