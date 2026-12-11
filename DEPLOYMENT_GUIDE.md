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
