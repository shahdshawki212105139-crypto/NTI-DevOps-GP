# NTI DevOps Project – Deployment Guide

## 1. Project Overview

This project deploys a Flask application connected to a PostgreSQL database using Docker and AWS services.

The deployment covers:
- Local development using Docker Compose.
- Container image management using Amazon ECR.
- Application hosting using Amazon EC2 Auto Scaling.
- Load balancing using an Application Load Balancer (ALB).
- Managed PostgreSQL database using Amazon RDS.
- Secure database credentials using AWS Secrets Manager.

## 2. Prerequisites

### Local Environment
- Python 3.12
- Docker Desktop
- Docker Compose
- Git

### AWS Environment
- AWS account
- Amazon VPC
- Public and private subnets across two Availability Zones
- IAM roles and permissions
- Amazon ECR repository
- Amazon EC2 Auto Scaling Group
- Application Load Balancer
- Amazon RDS PostgreSQL
- AWS Secrets Manager

## 3. Project Structure

- `app.py`: Flask application.
- `db.py`: PostgreSQL connection pool.
- `Dockerfile`: Application image configuration.
- `docker-compose.yml`: Application and database services.
- `.env.example`: Example environment variables.
- `.env`: Local environment variables.
- `.dockerignore`: Files excluded from Docker build context.
- `.gitignore`: Files excluded from Git.
- `.github/`: CI workflow configuration.

## 4. Local Environment Configuration

Copy the example environment file:

    copy .env.example .env

Configure the database variables in `.env`.

Never commit `.env` or expose database credentials.

## 5. Run the Application Locally

Build and start the application:

    docker compose up --build -d

Check running services:

    docker compose ps

View application logs:

    docker compose logs app

View database logs:

    docker compose logs postgres

## 6. Application Endpoints

Local application endpoints:

- `http://localhost:3000/`
- `http://localhost:3000/healthz`
- `http://localhost:3000/db-check`
- `http://localhost:3000/db-write-test`
- `http://localhost:3000/db-read-test`

## 7. Persistent Database Storage

PostgreSQL data is stored in the named Docker volume:

    postgres_data

The volume remains available after running:

    docker compose down

To remove containers and the database volume permanently:

    docker compose down -v

Warning: This deletes the local database data.

## 8. AWS Architecture

The AWS deployment uses the following architecture:

1. The Application Load Balancer receives incoming HTTP/HTTPS requests.
2. HTTP traffic is redirected to HTTPS.
3. The ALB forwards requests to the application target group.
4. EC2 instances run the Flask application inside Docker containers.
5. Nginx acts as a reverse proxy and forwards requests to the application on port 3000.
6. The application connects to the private Amazon RDS PostgreSQL database.
7. Database credentials are retrieved securely from AWS Secrets Manager.
8. Docker images are stored in Amazon ECR.
9. Auto Scaling maintains the required number of application instances across two Availability Zones.

### AWS Region

    eu-north-1

### Main AWS Resources

- VPC: `nti-devops-vpc-vpc`
- Application Load Balancer: `shahd-nti-app-alb`
- Target Group: `nti-app-tg`
- Auto Scaling Group: `shahd-nti-asg`
- Launch Template: `shahd-nti-app-template`
- ECR Repository: `nti-app`
- RDS Database: `nti-postgres-db`

## 9. Docker Image and Amazon ECR

The application image is stored in Amazon ECR.

Repository URI:

    238620264895.dkr.ecr.eu-north-1.amazonaws.com/nti-app

The EC2 instances retrieve the image from ECR during bootstrap using their IAM instance role.

## 10. Amazon RDS and Secrets Manager

The application uses Amazon RDS PostgreSQL.

Database configuration:
- Engine: PostgreSQL
- Database: `postgres`
- Port: `5432`
- Deployment: Private network access

Database credentials are stored in AWS Secrets Manager.

The EC2 instance IAM role has permission to retrieve the required secret.

Credentials are provided to the application through its environment configuration and are not hardcoded into the application image.

## 11. Application Load Balancer

The Application Load Balancer distributes incoming requests across registered EC2 instances.

Configuration:
- HTTPS listener on port 443.
- HTTP listener on port 80 redirects to HTTPS.
- Target Group: `nti-app-tg`.
- Health check path: `/healthz`.

The health check verifies application availability.

## 12. Auto Scaling Configuration

The Auto Scaling Group is configured with:

- Minimum capacity: 1
- Desired capacity: 1
- Maximum capacity: 2
- Multiple Availability Zones
- Launch Template: `shahd-nti-app-template`
- Default Launch Template Version: 3

EC2 instances are configured automatically using EC2 User Data.

The bootstrap process:
1. Installs Docker and Nginx.
2. Starts the required services.
3. Authenticates with Amazon ECR.
4. Retrieves database credentials from Secrets Manager.
5. Downloads the application image.
6. Starts the Docker container.
7. Configures Nginx as a reverse proxy.

## 13. Auto Healing Verification

Auto Healing was tested by terminating an application instance.

The Auto Scaling Group detected the unhealthy or terminated instance and automatically launched a replacement.

The replacement instance successfully joined the Auto Scaling Group and became healthy.

The replacement was also verified through the Target Group health checks.

## 14. Stop the Local Application

    docker compose down

To remove local containers and database storage permanently:

    docker compose down -v

## 15. AWS Cost Management

AWS resources may continue generating charges while running.

Before pausing the project, review the following resources:
- EC2 instances and Auto Scaling Group.
- Application Load Balancer.
- NAT Gateway.
- Amazon RDS.
- Related storage and networking resources.

Review resource dependencies before deleting anything.

## 16. Troubleshooting

### Check Docker Services

    docker compose ps

### View Application Logs

    docker compose logs app

### View Database Logs

    docker compose logs postgres

### Check Nginx Configuration on EC2

    sudo nginx -t

### Check Application Container on EC2

    sudo docker ps -a

### Check Application Health on EC2

    curl -i http://localhost/healthz

### Check Cloud-init Logs

    sudo tail -n 100 /var/log/cloud-init-output.log


## 17. AWS Resource Inventory

| Resource Type | Resource Name | Purpose | Key Configuration |
|---|---|---|---|
| VPC | nti-devops-vpc-vpc | Isolated network | CIDR: 10.20.0.0/16 |
| Public Subnet | Public Subnet 1a | ALB and NAT connectivity | eu-north-1a |
| Private Subnet | Private Subnet 1a | Application hosting | 10.20.128.0/20 |
| Private Subnet | Private Subnet 1b | Application hosting | 10.20.144.0/20 |
| NAT Gateway | NAT Gateway | Outbound internet access | Public subnet |
| ALB | shahd-nti-app-alb | HTTPS traffic distribution | HTTPS 443, HTTP 80 redirect |
| Target Group | nti-app-tg | Application health monitoring | HTTP, /healthz |
| Auto Scaling Group | shahd-nti-asg | Instance management | Min 1, Desired 1, Max 2 |
| Launch Template | shahd-nti-app-template | EC2 configuration | Amazon Linux 2023, t3.micro, Version 3 |
| Security Group | nti-app-sg | Application traffic control | Port 80 from ALB SG |
| Security Group | nti-db-sg | Database access control | Port 5432 from App SG |
| IAM Role | shahd-nti-ec2-role | EC2 permissions | SSM, ECR, Secrets Manager |
| ECR Repository | nti-app | Container image storage | Private repository |
| RDS Database | nti-postgres-db | PostgreSQL database | PostgreSQL, private access |
| DB Subnet Group | nti-db-subnet-group | Database networking | Private subnets in two AZs |
| Secrets Manager | RDS-managed secret | Secure DB credentials | Retrieved by EC2 role |
| S3 Gateway Endpoint | S3 Gateway Endpoint | Private S3 access | Private route table |

## 18. Security Configuration

The deployment follows network isolation and least-privilege principles.

- The Application Load Balancer is the public entry point.
- Application EC2 instances are deployed in private subnets.
- EC2 instances do not accept direct public inbound application traffic.
- The application Security Group allows inbound HTTP traffic only from the ALB Security Group.
- The database Security Group allows PostgreSQL traffic only from the application Security Group.
- RDS is configured without public access.
- EC2 instances use an IAM instance role instead of hardcoded AWS credentials.
- Database credentials are stored in AWS Secrets Manager.
- AWS Systems Manager Session Manager is used for administrative access without requiring public SSH access.
- HTTP requests to the ALB are redirected to HTTPS.

## 19. AWS Console Deployment Procedure

The AWS infrastructure was provisioned using the AWS Management Console.

The main deployment sequence is:

1. Create a VPC with public and private subnets across two Availability Zones.
2. Configure Internet Gateway, NAT Gateway, route tables, and the S3 Gateway Endpoint.
3. Create application and database Security Groups.
4. Create the EC2 IAM role and attach the required permissions.
5. Create the private Amazon ECR repository.
6. Build and push the application Docker image to ECR.
7. Create the RDS PostgreSQL database and its private DB subnet group.
8. Store database credentials in AWS Secrets Manager.
9. Create the EC2 Launch Template with the application bootstrap User Data.
10. Create the Target Group and configure the /healthz health check.
11. Create the Application Load Balancer and configure HTTPS and HTTP redirect listeners.
12. Create the Auto Scaling Group using private subnets in two Availability Zones.
13. Attach the Target Group to the Auto Scaling Group.
14. Verify HTTPS access, application health, database connectivity, and automatic instance replacement.

## 20. AWS Infrastructure Cleanup

Before deleting the environment, ensure that required screenshots and project evidence have been saved.

Recommended cleanup sequence:

1. Set the Auto Scaling Group desired capacity to zero and delete the Auto Scaling Group.
2. Delete the Launch Template if it is no longer needed.
3. Delete the Application Load Balancer.
4. Delete the Target Group.
5. Delete the RDS database after taking a final snapshot if the data must be retained.
6. Delete the DB subnet group after the database is removed.
7. Delete the NAT Gateway and release its associated Elastic IP.
8. Delete the S3 Gateway Endpoint.
9. Delete the route tables and their subnet associations.
10. Delete the Security Groups after all dependent resources are removed.
11. Delete the subnets and then the VPC.
12. Remove unused ECR images and repositories if no longer required.
13. Review IAM roles and Secrets Manager secrets, and remove only resources that are no longer required.

Check AWS Billing after cleanup to confirm that billable resources have been removed.

## 21. Database Service Selection

Amazon RDS PostgreSQL was selected instead of installing and managing PostgreSQL on an EC2 instance.

Reasons for this choice:

- AWS manages database infrastructure and routine maintenance.
- Automated backup capabilities are available.
- Database management requires less operational effort.
- The database can remain isolated in private subnets.
- Application instances can connect securely through Security Groups.
- Separating the application and database layers improves maintainability.

The selected RDS deployment uses a Single-AZ configuration to keep the training environment and running costs relatively low.

## 22. Deployment Evidence

The following screenshots are collected as deployment evidence:

- Application successfully accessible through HTTPS.
- HTTP listener redirecting requests to HTTPS.
- Target Group showing healthy application instances.
- Two healthy EC2 instances running in separate Availability Zones.
- Auto Scaling Group configuration showing Min 1, Desired 1, Max 2.
- Auto Scaling Activity History showing automatic replacement of an unhealthy instance.
- RDS PostgreSQL database configuration.
- Security Group rules for application and database access.
- ECR repository containing the application image.
- Secrets Manager configuration.