# Lab 4A · Gate 01 — Declarative vs Imperative
**Student:** Ben Tucker · **Class 8, Module 1** · No AWS deployment, no credentials, state or plans in this file.

## 1. Imperative vs declarative (my own words)
Answer: Imperative = I tell the computer HOW to build something, step by step, like a recipe. Example tool: Bash. Declarative = I tell the computer WHAT I want at the end, like a picture of the cake, and Terraform works out the steps. Example tool: Terraform

## 2. Four operations the Bash example performs
1. create (the VPC)
2. save the ID
3. wait for it to be ready 
4. turn on DNS support

## 3. In `resource "aws_vpc" "balerica"`
- Resource type: aws_vpc
- Local name: balerica
- Address: aws_vpc.balerica

## 4. How does the subnet get its VPC ID without copying it from the console?
Answer: The subnet doesn't copy the ID. Instead it points to the VPC using aws_vpc.balerica.id, and Terraform fills in the real ID after the VPC is built.
Because the subnet points at the VPC, Terraform knows to build the VPC first, then the subnet.

## 5. All nine subnet CIDRs with prefix `10.30`
| Tier | AZ A | AZ B | AZ C |
|---|---|---|---|
| Public | 10.30.1.0/24 | 10.30.2.0/24 | 10.30.3.0/24 |
| Private 1 | 10.30.11.0/24 | 10.30.12.0/24 | 10.30.13.0/24 |
| Private 2 | 10.30.21.0/24 | 10.30.22.0/24 | 10.30.23.0/24 |

## 6. Bash excerpt run twice vs a second Terraform plan after a successful apply
Answer:  Bash run twice might make 2 VPCs because it doesn't check if the VPC already exists. 
 A second terraform plan says no changes because it checks the state file and AWS, and everything already matches.

## 7. Why my AMI does not decide which VPC the instance is in
Answer: The AMI decides what's inside the server. The subnet decides the VPC, because the EC2 goes in a subnet, and the subnet belongs to the VPC.

## 8. A colleague deleted state, but the AWS resources still exist
- Risk: Terraform forgets what it built. So next time it might try to build duplicates.
- First action: Stop, don't run apply.
- Second action: Check the account and the backend.
- Third action: Tell the owner.

## 9. Someone removed an EC2 resource block and the plan shows 1 destroy. Why stop?
Answer: Terraform thinks you don't want it anymore, so it plans to destroy it. I should stop and investigate why it was removed, because if I apply, the real server gets destroyed. If it was a mistake, put the block back.

## 10. I only meant to change a Name tag, but the plan shows 17 destroys. What do I do?
Answer: A Name tag change should only show 1 to change. If the plan shows 17 destroys, something is wrong, so I should not run apply. I should check the folder, the account, and the plan, and tell the owner.
