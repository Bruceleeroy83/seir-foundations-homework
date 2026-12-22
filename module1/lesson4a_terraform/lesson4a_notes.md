# Lesson 4A Notes: Terraform (Ben Tucker)

## What Terraform did (files 0–1 rebuild)

<!-- 5+ sentences, my own words -->
I ran terraform plan and the plan said 1 to add, because the state was empty and the code had 1 VPC.
 Before apply, the VPC id said "(known after apply)", because AWS hadn't built it yet.
I typed yes, then AWS built the VPC named app1 in 7 seconds and gave it the ID vpc-051d981f01d04ad06.
The console showed the same ID, which proves Terraform really built the VPC in AWS.
When I ran terraform init, it downloaded the AWS provider, because Terraform needs it to talk to AWS.
In aws_vpc.app1, aws_vpc is the resource type and app1 is the local name I gave it.
Right now my state lives in the terraform.tfstate file in my class5 folder on my Mac. I must not delete it, because then Terraform would forget what it built, and it might try to build a second VPC.
When I tried to run my command, my paste got mixed up with sudo, and I got a "bad pattern" error. I fixed it by pressing Control + C and pasting again.
## Mistakes I made
- I typed rue instead of true → fixed the typo and ran terraform init again
- I pasted hcl on line 1 → deleted that line
- I typed cd terraforma_sat → fixed the folder name


## Commands I now know by heart
- terraform init → setup the folder and download plugins
- terraform plan → preview what would change 
- terraform apply → built it then it asks and I say yes
- terraform destroy → tear down
- terraform state list → shows what Terraform built 
- pwd → shows which folder I'm in.



## My own VPC (BAM_8.1)
- **What I built:** I built `vpc-0b2deb3fe922c0e00` with CIDR `10.183.0.0/16`, in its own folder `bam8_mine`.
- **Where Terraform showed my `Owner` tag:** It showed in `terraform state show` and `terraform destroy`. (Also in `terraform plan` before apply, with a `+`.)
- **Why a separate folder is safe:** Because each folder has its own state, so destroy only touches `bam8_mine`. My destroy said **1 to destroy**, not 18, so nothing in `class5_21runs` was touched.
- 📸 Evidence: `screenshots/BAM_8.1.jpg` (plan 1 to add → apply → state show → 1 destroyed → `state list` empty, account number covered)

## Remote state and the network (class 5 lab)
- **Why the bucket has its own project:** Because `terraform destroy` would have deleted the bucket too. My state file lives in that bucket, so `bootstrap_state` keeps it safe in its own folder.
- **What `-migrate-state` moved, and how I proved it:** It moved the state file (`terraform.tfstate`) from my Mac to S3. I proved it with `aws s3api head-object`: the size (**2196 bytes**) matched my local file, and it was encrypted (**AES256**).
- **IGW vs NAT:** The IGW lets traffic go both ways (public subnets). The NAT only lets private subnets go out, so nobody on the internet can start a conversation in.
- **One NAT in `1a`:** If `1a` goes down, `1b` and `1c` lose internet too, because they can't get out. That's a single point of failure. The fix is one NAT per zone (BAM_9.2), which costs more.
- **Why I destroyed it, and what I kept:** The NAT costs money every hour, so I destroyed the network (**18 destroyed**). I kept the S3 bucket, because it holds my state and it's in its own project.
- 📸 Evidence: `tf_bootstrap.jpg` · `tf_migrate.jpg` · `tf_network_apply.jpg` · `tf_network_console.jpg` · `tf_destroy.jpg`

## 21 runs (class5_21runs)
- **run 1 vs run 21 time:** run01 took 17 minutes and run21 took 6 minutes.
- **What got faster, and why:** I got faster at the find and replace because I figured out how easy it is after you keep doing it over and over, 21 times.
- **What broke:** On run02 I put run02 in the top box instead of run01, and it said "No results found". I learned the top box is the old word and the bottom box is the new word. On run07 my first picture was on the Details tab, and it showed my account number, so I took it again on the Resource map tab.
- **Why renaming = destroy + recreate:** You can't change a VPC's CIDR after it's built, so Terraform has to destroy the old one and create a new one (`-/+` in the plan, "forces replacement").
- **Why I destroyed after every run:** Because the NAT costs money every hour, so I destroyed it right after each run. After run21 I checked: 0 NAT gateways, 0 Elastic IPs, only my default VPC left.
- 📸 Evidence: `runs/run01/` … `runs/run21/` (each: `runNN_resource_map.jpg` + `tfplan-<timestamp>.txt`, every plan **18 to add**, every destroy **18 destroyed**)
