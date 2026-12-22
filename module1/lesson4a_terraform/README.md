# Lesson 4A: Terraform (Week 9) · Ben Tucker

Region: **eu-west-1** (Ireland) · Time zone: **America/Denver** · Account number hidden as `XXXXXXXXXXXX` in every picture.

## Terraform build evidence (Section 7.4)

| Date (local) | Time zone | Region | VPC ID | CIDR | Terraform version | AWS provider version | `apply` result | Screenshots |
|--------------|-----------|--------|--------|------|-------------------|----------------------|----------------|-------------|
| 2026-12-13 | America/Denver | eu-west-1 | vpc-051d981f01d04ad06 | 10.32.0.0/16 | 1.17.3 | 3.76.1 | Apply complete! Resources: 1 added | `screenshots/tf_apply.jpg`, `screenshots/tf_vpc_console.jpg` |

## Class 5 lab evidence (Section 8.6)

| Date (local) | Time zone | Bucket name (account number blurred) | State key | VPC ID | NAT gateway ID | Resources added (8.4) | Resources destroyed (8.5) | Screenshots |
|--------------|-----------|--------------------------------------|-----------|--------|----------------|-----------------------|---------------------------|-------------|
| 2026-12-14 (bucket) · 2026-12-18 (migrate, network, destroy) | America/Denver | seir-tfstate-XXXXXXXXXXXX-bentucker | class5/terraform.tfstate | vpc-051d981f01d04ad06 | nat-02e8cb81af9845d5f | 17 | 18 | `tf_bootstrap.jpg`, `tf_migrate.jpg`, `tf_network_apply.jpg`, `tf_network_console.jpg`, `tf_destroy.jpg` |

## 21 deployments evidence (Section 10.5)

| Run | Date (local) | Terraform resource | `Name` tag | VPC CIDR | Plan file | Plan says | Destroyed? | Screenshot |
|-----|--------------|--------------------|------------|----------|-----------|-----------|------------|------------|
| 01 | 2026-12-19 | `aws_vpc.run01` | run01 | 10.183.0.0/16 | `run01/tfplan-1797696230.txt` | 18 to add | Yes — 18 destroyed | `runs/run01/run01_resource_map.jpg` |
| 02 | 2026-12-19 | `aws_vpc.run02` | run02 | 10.184.0.0/16 | `run02/tfplan-1797698505.txt` | 18 to add | Yes — 18 destroyed | `runs/run02/run02_resource_map.jpg` |
| 03 | 2026-12-19 | `aws_vpc.run03` | run03 | 10.185.0.0/16 | `run03/tfplan-1797699476.txt` | 18 to add | Yes — 18 destroyed | `runs/run03/run03_resource_map.jpg` |
| 04 | 2026-12-19 | `aws_vpc.run04` | run04 | 10.186.0.0/16 | `run04/tfplan-1797701537.txt` | 18 to add | Yes — 18 destroyed | `runs/run04/run04_resource_map.jpg` |
| 05 | 2026-12-19 | `aws_vpc.run05` | run05 | 10.187.0.0/16 | `run05/tfplan-1797702181.txt` | 18 to add | Yes — 18 destroyed | `runs/run05/run05_resource_map.jpg` |
| 06 | 2026-12-19 | `aws_vpc.run06` | run06 | 10.188.0.0/16 | `run06/tfplan-1797702768.txt` | 18 to add | Yes — 18 destroyed | `runs/run06/run06_resource_map.jpg` |
| 07 | 2026-12-19 | `aws_vpc.run07` | run07 | 10.189.0.0/16 | `run07/tfplan-1797703425.txt` | 18 to add | Yes — 18 destroyed | `runs/run07/run07_resource_map.jpg` |
| 08 | 2026-12-20 | `aws_vpc.run08` | run08 | 10.190.0.0/16 | `run08/tfplan-1797781382.txt` | 18 to add | Yes — 18 destroyed | `runs/run08/run08_resource_map.jpg` |
| 09 | 2026-12-20 | `aws_vpc.run09` | run09 | 10.191.0.0/16 | `run09/tfplan-1797782180.txt` | 18 to add | Yes — 18 destroyed | `runs/run09/run09_resource_map.jpg` |
| 10 | 2026-12-20 | `aws_vpc.run10` | run10 | 10.192.0.0/16 | `run10/tfplan-1797782693.txt` | 18 to add | Yes — 18 destroyed | `runs/run10/run10_resource_map.jpg` |
| 11 | 2026-12-20 | `aws_vpc.run11` | run11 | 10.193.0.0/16 | `run11/tfplan-1797783255.txt` | 18 to add | Yes — 18 destroyed | `runs/run11/run11_resource_map.jpg` |
| 12 | 2026-12-20 | `aws_vpc.run12` | run12 | 10.194.0.0/16 | `run12/tfplan-1797783786.txt` | 18 to add | Yes — 18 destroyed | `runs/run12/run12_resource_map.jpg` |
| 13 | 2026-12-20 | `aws_vpc.run13` | run13 | 10.195.0.0/16 | `run13/tfplan-1797784319.txt` | 18 to add | Yes — 18 destroyed | `runs/run13/run13_resource_map.jpg` |
| 14 | 2026-12-20 | `aws_vpc.run14` | run14 | 10.196.0.0/16 | `run14/tfplan-1797784788.txt` | 18 to add | Yes — 18 destroyed | `runs/run14/run14_resource_map.jpg` |
| 15 | 2026-12-21 | `aws_vpc.run15` | run15 | 10.197.0.0/16 | `run15/tfplan-1797895743.txt` | 18 to add | Yes — 18 destroyed | `runs/run15/run15_resource_map.jpg` |
| 16 | 2026-12-21 | `aws_vpc.run16` | run16 | 10.198.0.0/16 | `run16/tfplan-1797897940.txt` | 18 to add | Yes — 18 destroyed | `runs/run16/run16_resource_map.jpg` |
| 17 | 2026-12-21 | `aws_vpc.run17` | run17 | 10.199.0.0/16 | `run17/tfplan-1797898863.txt` | 18 to add | Yes — 18 destroyed | `runs/run17/run17_resource_map.jpg` |
| 18 | 2026-12-21 | `aws_vpc.run18` | run18 | 10.200.0.0/16 | `run18/tfplan-1797899710.txt` | 18 to add | Yes — 18 destroyed | `runs/run18/run18_resource_map.jpg` |
| 19 | 2026-12-21 | `aws_vpc.run19` | run19 | 10.201.0.0/16 | `run19/tfplan-1797900291.txt` | 18 to add | Yes — 18 destroyed | `runs/run19/run19_resource_map.jpg` |
| 20 | 2026-12-21 | `aws_vpc.run20` | run20 | 10.202.0.0/16 | `run20/tfplan-1797900895.txt` | 18 to add | Yes — 18 destroyed | `runs/run20/run20_resource_map.jpg` |
| 21 | 2026-12-21 | `aws_vpc.run21` | run21 | 10.203.0.0/16 | `run21/tfplan-1797901397.txt` | 18 to add | Yes — 18 destroyed | `runs/run21/run21_resource_map.jpg` |

## Evidence table (Section 12)

| Item | File | Done? |
|------|------|-------|
| Maarek SAA — Section 12 (Amazon S3 Introduction) quiz completed | `screenshots/Maarek_Section12_quiz.jpg` | Yes (7/7) |
| Maarek SAA — Section 13 (Advanced Amazon S3) quiz completed | `screenshots/Maarek_Section13_quiz.jpg` | Yes (9/9) |
| Udemy — Terraform certification course, Sections 3–4 | `screenshots/Udemy_TFCert_Sections3-4.jpg` | Yes (Section 3: 10/10, Section 4: 13/13) |
| Udemy — AWS Terraform course, Section 2 (videos 10–16) and Section 3 | `screenshots/Udemy_AWSTF_Sections2-3.jpg` | Yes |
| Week 7 — everything, including BAM_7.1–7.7 | `../lesson4_vpc/` (every file in Section 3) | No (only BAM_7.3 still open: approved 12/22, computer screenshot and my review of his CR pending) |
| Terraform prerequisite check — every check passing | `screenshots/tf_prereq_check.jpg` | Yes |
| Terraform build — apply, state list, state show | `screenshots/tf_apply.jpg` | Yes |
| VPC `app1` in the console, `eu-west-1` | `screenshots/tf_vpc_console.jpg` | Yes |
| Terraform build evidence table (Section 7.4) | in this README | Yes |
| Notes: What Terraform did | `lesson4a_notes.md` | Yes |
| Class 5 lab — S3 bucket bootstrapped | `screenshots/tf_bootstrap.jpg` | Yes |
| Class 5 lab — state migrated to S3, exit code 0 | `screenshots/tf_migrate.jpg` | Yes |
| Class 5 lab — files 2–5 applied, 18 resources | `screenshots/tf_network_apply.jpg`, `screenshots/tf_network_console.jpg` | Yes |
| Class 5 lab — network destroyed with a reviewed plan | `screenshots/tf_destroy.jpg` | Yes |
| Class 5 lab evidence table (Section 8.6) | in this README | Yes |
| Notes: Remote state and the network | `lesson4a_notes.md` | Yes |
| 21 deployments — resource map + plan text for each run | `runs/run01/` … `runs/run21/` | Yes |
| 21 deployments evidence table (Section 10.5) | in this README | Yes |
| Notes: 21 runs | `lesson4a_notes.md` | Yes |
| Terraform interview quiz (12 questions, collaborative — names and sources on every answer) | `terraform_interview_BenTucker.txt` | Yes (worked Solo, my spotter wasn't available) |
| **BAM_8.1** — my own VPC built, checked, and destroyed | `screenshots/BAM_8.1.jpg` | Yes |
| Notes: My own VPC (BAM_8.1) | `lesson4a_notes.md` | Yes |

- **Link to my Week 7 folder on GitHub:** https://github.com/Bruceleeroy83/seir-foundations-homework/tree/main/module1/lesson4_vpc
- **Week 7 and Week 8 items I finished this week:** BAM_7.1 (`check_my_vpc.py`, PLAN OK) · BAM_7.2 (Jira space, 18 tickets, 23 points) · BAM_7.6 (`vpc_to_jira.py`, SEIR-1 + 14 tasks) · BAM_7.7 (runbook Steps 0–3) · BAM_7.5 (teardown ticket SNB-20, Done). Still open: BAM_7.3 (approved 12/22 by T. Hasan Johnson; computer screenshot and my review of his CR pending).
- **My change control ticket key (BAM_9.4, extra credit):** Not done.
- **Did the prerequisite script pass on the first try? If not, what did you fix?** All 6 checks passed, but the first picture didn't have `whoami && date`, so I ran it again with `whoami && date` and took a new picture.
- **My class VPC ID (`app1`) from Terraform:** vpc-051d981f01d04ad06
- **Confirmation that the class network (and its NAT gateway) is destroyed, and my S3 state bucket is kept:** Yes. 18 destroyed on 2026-12-18, and the NAT `nat-02e8cb81af9845d5f` is gone. My bucket `seir-tfstate-XXXXXXXXXXXX-bentucker` is kept, because it holds my state.
- **My practice VPC's CIDR (BAM_8.1), and confirmation that it's destroyed:** 10.183.0.0/16 (`vpc-0b2deb3fe922c0e00`). Destroyed on 2026-12-19: 1 destroyed, and `state list` was empty.
