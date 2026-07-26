# AWS Security Group Compliance Checker

## Project Overview

The AWS Security Group Compliance Checker is a serverless security auditing solution that automatically checks AWS EC2 Security Groups for insecure inbound rules.

The solution runs automatically every hour using Amazon EventBridge Scheduler, invokes an AWS Lambda function, scans all Security Groups, identifies security policy violations (such as SSH or RDP open to the internet), stores a compliance report in Amazon S3, and sends an email notification using Amazon SNS.

---

## Architecture Diagram

The AWS Security Group Compliance Checker is a serverless solution that automatically audits EC2 Security Groups every hour. Amazon EventBridge triggers an AWS Lambda function, which checks security group rules, stores compliance reports in Amazon S3, and sends email notifications through Amazon SNS.

![Architecture Diagram](screenshots/architecture-diagram.png)

---

# Architecture

```
             EventBridge Scheduler
                     │
                     ▼
             AWS Lambda Function
                     │
      ┌──────────────┼──────────────┐
      ▼              ▼              ▼
  EC2 Security    Amazon S3      Amazon SNS
   Groups         Reports        Email Alert
```

---

# AWS Services Used

- AWS Lambda
- Amazon EC2
- Amazon S3
- Amazon SNS
- Amazon EventBridge Scheduler
- AWS IAM

---

# IAM Permissions Required

The Lambda execution role requires permissions to:

- Read EC2 Security Groups
- Upload reports to Amazon S3
- Publish notifications to Amazon SNS
- Write logs to CloudWatch

Typical permissions include:

- ec2:DescribeSecurityGroups
- s3:PutObject
- sns:Publish
- logs:CreateLogGroup
- logs:CreateLogStream
- logs:PutLogEvents

---

# Deployment Steps

## Step 1

Create an S3 bucket for storing compliance reports.

## Step 2

Create an SNS Topic and subscribe your email.

## Step 3

Create an IAM Role with required permissions.

## Step 4

Create the Lambda function.

## Step 5

Upload the Python Lambda code.

## Step 6

Configure environment variables if required.

## Step 7

Create an EventBridge Scheduler using:

rate(1 hour)

## Step 8

Test the Lambda function.

## Step 9

Verify:

- Report uploaded to S3
- Email notification received
- Scheduler executes automatically

---

# Compliance Rules Implemented

The Lambda checks for Security Groups allowing unrestricted access from:

0.0.0.0/0

on sensitive ports:

- 22 (SSH)
- 3389 (RDP)

These rules are reported as Non-Compliant.

---

# Sample Compliance Report

```json
{
  "scan_time": "2026-07-26T10:30:00Z",
  "violations": [
    {
      "SecurityGroup": "sg-0123456789",
      "Port": 22,
      "Source": "0.0.0.0/0",
      "Status": "Non-Compliant"
    }
  ]
}
```

---

# Lambda Function

The Lambda function performs the following tasks:

- Retrieves all Security Groups
- Checks inbound rules
- Detects violations
- Generates JSON report
- Uploads report to Amazon S3
- Sends SNS email notification

Source code is available in:

```
src/lambda_function.py
```

---

# Screenshots

## Lambda Function

![Lambda Function](screenshots/lambda-function.png)

## EventBridge Scheduler

![EventBridge Scheduler](screenshots/eventbridge-scheduler.png)

## IAM Role

![IAM Role](screenshots/iam-role.png)

## S3 Bucket

![S3 Bucket](screenshots/s3-bucket.png)

## SNS Email Notification

![SNS Email Notification](screenshots/sns-email.png)

## CloudWatch Logs

![CloudWatch Logs](screenshots/cloudwatch-logs.png)
    
---

# Challenges Faced

- Configuring IAM permissions correctly
- Resolving Lambda timeout issue
- Setting up EventBridge Scheduler
- Testing SNS email delivery
- Uploading reports successfully to Amazon S3

---

# Project Outcome

The solution successfully performs automated Security Group compliance checks every hour.

Features include:

- Automated execution
- Serverless architecture
- Compliance report generation
- Report storage in Amazon S3
- Email notification through Amazon SNS

---

# Repository Structure

```
aws-sg-compliance-checker/
│
├── README.md
├── src/
│   └── lambda_function.py
└── screenshots/
```

---

# Author

Prem Nayan

B.Tech CSE (AI & ML)

Lovely Professional University
