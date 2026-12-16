# CN_lab_ALB_Section_E

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Assignment (Post Class)
- **Questions:** 1
- **Assignments list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Assignments&subject=pz6ryvtph9zi
- Each question below has its own original link.

---

## Questions

### Question 1/1: CN_Lab: Application Load Balancer

**Type:** Game · **Difficulty:** Medium

**Original link:** https://my.newtonschool.co/playground/game/gmd7b65c0e0w/

#### In-Class Lab – Build a Highly Available Web App with an Application Load Balancer

In this lab you will build a fault-tolerant web architecture on AWS from scratch. Two web servers, each in a different data-centre zone, sit behind an **Application Load Balancer (ALB)** that distributes traffic between them. You will then deliberately stop one server and watch the ALB silently switch all traffic to the surviving one — with zero changes on your part.

#### Architecture you will build

```
              Internet
                 │
       ┌─────────▼──────────┐
       │ Application Load   │
       │     Balancer       │
       └────────┬───────────┘
                │
       ┌────────▼───────────┐
       │    Target Group    │
       └──────┬─────────────┘
              │
   ┌──────────┴──────────┐
   │                     │
┌──▼────────┐      ┌─────▼──────┐
│  EC2-A    │      │   EC2-B    │
│  AZ-1     │      │   AZ-2     │
│ "Instance │      │ "Instance  │
│    A"     │      │    B"      │
└───────────┘      └────────────┘
```

EC2-A and EC2-B serve **different pages** so you can see exactly which instance the ALB is sending you to. When EC2-A is stopped, every reload will show EC2-B's page — no error, no downtime.

---

#### ⚠ Tag Rule — apply to every resource you create

|  Key |  Value |
|---|---|
|  `Project` |  `ha-web-app` |  

The grader finds your work by this tag. A resource without it is invisible to the grader.

Region for this entire lab: **us-east-1 (N. Virginia)**

---

#### Part 1 – Create the VPC and Network

#### Step 1.1 – Create the VPC

1. Search for **VPC** in the AWS Console. Open the VPC service.
2. Left menu → **Your VPCs** → **Create VPC**.
3. Select **VPC only**.
4. Fill in:

|  Field |  Value |
|---|---|
|  Name tag |  `ha-vpc` |  
|  IPv4 CIDR |  `10.0.0.0/16` |  
|  Tenancy |  Default |  

5. Tags → add `Project` = `ha-web-app`. Click **Create VPC**.

#### Step 1.2 – Create Subnet A (AZ us-east-1a)

1. Left menu → **Subnets** → **Create subnet**.
2. VPC: select `ha-vpc`.
3. Subnet settings:

|  Field |  Value |
|---|---|
|  Subnet name |  `ha-subnet-az1` |  
|  Availability Zone |  `us-east-1a` |  
|  IPv4 CIDR |  `10.0.1.0/24` |  

4. Add tag `Project` = `ha-web-app`.

#### Step 1.3 – Create Subnet B (AZ us-east-1b)

Click **Add new subnet** on the same page:

|  Field |  Value |
|---|---|
|  Subnet name |  `ha-subnet-az2` |  
|  Availability Zone |  `us-east-1b` |  
|  IPv4 CIDR |  `10.0.2.0/24` |  

Add tag `Project` = `ha-web-app`. Click **Create subnet**.

#### Step 1.4 – Enable auto-assign public IP on both subnets

1. Select `ha-subnet-az1` → **Actions → Edit subnet settings**.
2. Check **Enable auto-assign public IPv4 address** → Save.
3. Repeat for `ha-subnet-az2`.

#### Step 1.5 – Create and attach an Internet Gateway

1. Left menu → **Internet Gateways** → **Create internet gateway**.
2. Name: `ha-igw`. Tag `Project` = `ha-web-app`. Create.
3. **Actions → Attach to VPC** → select `ha-vpc` → Attach.

#### Step 1.6 – Create a route table and connect it to the subnets

1. Left menu → **Route Tables** → **Create route table**.
2. Name: `ha-public-rt`. VPC: `ha-vpc`. Tag `Project` = `ha-web-app`. Create.
3. Select `ha-public-rt` → **Routes** tab → **Edit routes** → **Add route**:

|  Destination |  Target |
|---|---|
|  `0.0.0.0/0` |  Internet Gateway → `ha-igw` |  

Save changes.
4. **Subnet associations** tab → **Edit subnet associations** → check both `ha-subnet-az1` and `ha-subnet-az2` → Save.

---

#### Part 2 – Create Security Groups

We use two security groups: one for the ALB (accepts traffic from the internet) and one for the EC2 instances (accepts traffic *only from the ALB*, never directly from the internet). This is called **security group chaining**.

#### Step 2.1 – ALB Security Group

1. Left menu → **Security Groups** → **Create security group**.
2.  

|  Field |  Value |
|---|---|
|  Name |  `ha-alb-sg` |  
|  Description |  Allow HTTP from internet to ALB |  
|  VPC |  `ha-vpc` |  

3. Inbound rule: Type **HTTP**, Port **80**, Source **Anywhere-IPv4**.
4. Tag `Project` = `ha-web-app`. Create.

#### Step 2.2 – EC2 Security Group

1. Create security group again.
2.  

|  Field |  Value |
|---|---|
|  Name |  `ha-ec2-sg` |  
|  Description |  Allow HTTP only from ALB SG |  
|  VPC |  `ha-vpc` |  

3. Add **two** inbound rules:

|  Type |  Port |  Source |  Reason |
|---|---|---|---|
|  HTTP |  80 |  Custom → `ha-alb-sg` |  Only the ALB can send web traffic in |  
|  SSH |  22 |  Anywhere-IPv4 |  Troubleshooting access |  

For the HTTP rule, click the Source dropdown and select **Custom**, then search for and select `ha-alb-sg`.

4. Tag `Project` = `ha-web-app`. Create.

---

#### Part 3 – Launch EC2-A (Availability Zone 1)

EC2-A will serve a blue-themed page that says **"Instance A"**. This makes it visually clear which instance the ALB is routing to.

1. Search for **EC2** in the console. Click **Launch instance**.
2. Name: `ha-ec2-a`.
3. AMI: **Amazon Linux 2023 AMI** (default, leave as-is).
4. Instance type: `t2.micro`.
5. Key pair: select **vockey**.
6. Network settings → click **Edit**:

|  Field |  Value |
|---|---|
|  VPC |  `ha-vpc` |  
|  Subnet |  `ha-subnet-az1` (us-east-1a) |  
|  Auto-assign public IP |  Enable |  
|  Security group |  Select existing → `ha-ec2-sg` |  

7. Scroll down to **Advanced details** → expand → scroll to the bottom to find **User data**.
8. Paste the following script into the User data box:

```
#!/bin/bash
dnf install -y httpd
systemctl start httpd
systemctl enable httpd
cat > /var/www/html/index.html << 'EOF'
<!DOCTYPE html>
<html>
<head><title>Instance A</title></head>
<body style="font-family:sans-serif; padding:40px; background:#dbeafe;">
  <h1>You are on Instance A</h1>
  <p>Availability Zone: <strong>us-east-1a</strong></p>
  <p>The ALB routed your request to <strong>EC2-A</strong>.</p>
</body>
</html>
EOF
```

9. Tags → add `Project` = `ha-web-app`.
10. Click **Launch instance**.

---

#### Part 4 – Launch EC2-B (Availability Zone 2)

EC2-B will serve a green-themed page that says **"Instance B"**. When EC2-A is stopped, the browser will switch to this green page — proving the ALB shifted traffic automatically.

1. Click **Launch instance** again.
2. Name: `ha-ec2-b`.
3. AMI: **Amazon Linux 2023 AMI**.
4. Instance type: `t2.micro`.
5. Key pair: select **vockey**.
6. Network settings → click **Edit**:

|  Field |  Value |
|---|---|
|  VPC |  `ha-vpc` |  
|  Subnet |  `ha-subnet-az2` (us-east-1b) |  
|  Auto-assign public IP |  Enable |  
|  Security group |  Select existing → `ha-ec2-sg` |  

7. Scroll to **User data** and paste this *different* script:

```
#!/bin/bash
dnf install -y httpd
systemctl start httpd
systemctl enable httpd
cat > /var/www/html/index.html << 'EOF'
<!DOCTYPE html>
<html>
<head><title>Instance B</title></head>
<body style="font-family:sans-serif; padding:40px; background:#dcfce7;">
  <h1>You are on Instance B</h1>
  <p>Availability Zone: <strong>us-east-1b</strong></p>
  <p>The ALB routed your request to <strong>EC2-B</strong>.</p>
</body>
</html>
EOF
```

8. Tags → add `Project` = `ha-web-app`.
9. Click **Launch instance**.

Wait until both instances show **Instance state: Running** before continuing.

---

#### Part 5 – Create the Target Group

A **Target Group** holds the list of EC2 instances the ALB sends traffic to. The ALB continuously health-checks each target — if a target stops responding, the ALB removes it from rotation automatically.

1. In the EC2 left menu scroll down to **Target Groups** → **Create target group**.
2. Target type: **Instances**.
3.  

|  Field |  Value |
|---|---|
|  Target group name |  `ha-tg` |  
|  Protocol |  HTTP |  
|  Port |  80 |  
|  VPC |  `ha-vpc` |  
|  Protocol version |  HTTP1 |  

4. Health checks: Protocol HTTP, Path `/`. Leave other defaults.
5. Click **Next**.
6. On the **Register targets** page: check both `ha-ec2-a` and `ha-ec2-b` → click **Include as pending below** → **Create target group**.
7. Find `ha-tg` in the list → **Tags** tab → add `Project` = `ha-web-app`.

---

#### Part 6 – Create the Application Load Balancer

1. EC2 left menu → **Load Balancers** → **Create load balancer**.
2. Choose **Application Load Balancer** → Create.
3.  

|  Field |  Value |
|---|---|
|  Name |  `ha-alb` |  
|  Scheme |  **Internet-facing** |  
|  IP address type |  IPv4 |  

4. Network mapping: VPC = `ha-vpc`. Check **us-east-1a** → `ha-subnet-az1`. Check **us-east-1b** → `ha-subnet-az2`.
5. Security groups: remove the default, select `ha-alb-sg`.
6. Listeners: Protocol HTTP, Port 80, Default action → Forward to `ha-tg`.
7. Tags → add `Project` = `ha-web-app`.
8. Click **Create load balancer**.
9. Once created, open `ha-alb` and copy the **DNS name** (e.g. `ha-alb-xxxxxxxx.us-east-1.elb.amazonaws.com`). This is your test URL.

---

#### Part 7 – Verify the Setup

#### Step 7.1 – Wait for both targets to become healthy

1. **EC2 → Target Groups → ha-tg → Targets** tab.
2. Wait until both `ha-ec2-a` and `ha-ec2-b` show **Status: healthy**. This takes 2–3 minutes while Apache installs on boot.
3. Do not proceed until both are healthy.

#### Step 7.2 – Test in your browser

1. Open a new tab: `http://<your-ALB-DNS-name>`
2. You will see either the **blue "Instance A"** page or the **green "Instance B"** page.
3. Reload several times — the colour and instance name should alternate as the ALB round-robins between the two servers.

---

#### Part 8 – Simulate a Server Failure

You will now **stop EC2-A** (not terminate — stop is reversible). The ALB's health check will detect that EC2-A is no longer responding and will route 100% of traffic to EC2-B.

#### Step 8.1 – Stop EC2-A

1. Go to **EC2 → Instances**.
2. Select `ha-ec2-a`.
3. Click **Instance state → Stop instance** → confirm.

#### Step 8.2 – Watch the health check fail

1. Go to **Target Groups → ha-tg → Targets**.
2. Refresh every 15–20 seconds. You will see `ha-ec2-a`'s status change from **healthy** → **draining** → **unhealthy**.
3. The ALB stops sending traffic to an unhealthy target within one health-check cycle.

#### Step 8.3 – Test the ALB immediately

1. Go back to your browser tab and reload the page.
2. Every response now shows the **green "Instance B"** page — the ALB has silently routed all traffic to the surviving server.
3. There was no error page, no restart required, no manual action from you.

#### Step 8.4 – Bring EC2-A back (optional)

1. Select `ha-ec2-a` → **Instance state → Start instance**.
2. Wait for it to pass health checks in the target group again (2–3 min).
3. Reload the browser — the page alternates between blue and green again. Capacity fully restored.

---

#### Part 9 – Submit for Validation

**Before submitting:** make sure both instances are running and both show **Status: healthy** in the target group. The grader checks this live.

1. Go to the **Learner Lab** page → click **AWS Details**.
2. Copy the **Access Key ID**, **Secret Access Key**, and **Session Token** into the form below.
3. For Region enter **us-east-1**.
4. Submit. The grader reads your account read-only and checks each item below.

**Note:** Credentials expire when your lab session ends (~4 hours). Build and submit in one session.

---

#### What the grader checks

|  Check |  What it verifies |  Common reason to fail |
|---|---|---|  
|  VPC exists |  A custom VPC tagged `ha-web-app` exists in us-east-1 |  Used default VPC, or forgot the tag |  
|  Subnets in ≥2 AZs |  At least 2 subnets in different Availability Zones |  Both subnets accidentally in the same AZ |  
|  Internet Gateway attached |  IGW exists and is attached to the VPC |  Created IGW but forgot to attach it |  
|  Security group chaining |  EC2 instances accept port 80 only from `ha-alb-sg`, not from the internet directly |  Set EC2 SG source to 0.0.0.0/0 instead of the ALB SG |  
|  Internet-facing ALB across ≥2 AZs |  ALB scheme is internet-facing and spans both AZs |  ALB in only one AZ, or set to internal |  
|  2 healthy targets |  Both EC2-A and EC2-B are registered and passing health checks |  Apache not installed, wrong port, instances not registered to TG, or EC2-A still stopped |  
|  Site responds via ALB |  The ALB DNS name returns HTTP 200 |  Listener not configured, wrong security group on ALB |

---

## Topics covered

**Syllabus unit:** none. This is a Computer Networks AWS lab that the portal filed under AML - E.

- Building a highly available web app with an Application Load Balancer, VPC, subnets in two AZs and security-group chaining, Q1
