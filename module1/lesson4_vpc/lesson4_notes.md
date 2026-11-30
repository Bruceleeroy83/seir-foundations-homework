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
