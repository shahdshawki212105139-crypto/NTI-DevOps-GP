# Task 3 - Final Delivery

## Overview
Task 3 implements automated application deployment and infrastructure configuration using Ansible on AWS.

## Implementation
- Automated server configuration using reusable Ansible roles and playbooks.
- Configured Docker application deployment.
- Configured NGINX reverse proxy with HTTPS and HTTP-to-HTTPS redirection.
- Configured TLS certificates and security headers.
- Applied SSH hardening and host firewall configuration.
- Retrieved database credentials securely from AWS Secrets Manager.
- Configured PostgreSQL backup automation.
- Uploaded database backups to Amazon S3.
- Configured scheduled daily backups and S3 lifecycle retention.
- Implemented and validated database restore procedure.
- Configured AWS Auto Scaling Group and Application Load Balancer integration.

## Validation Results
- Ansible Lint: 0 failures, 0 warnings.
- Ansible idempotency: second run completed with changed=0.
- Ansible Check Mode: passed; 36 tasks OK, 0 changes, 0 failures.
- Application container: healthy.
- HTTPS health endpoint: HTTP 200.
- HTTP endpoint: HTTP 301 redirect.
- HTTPS ALB target health check: HTTP 200.
- Security headers: verified in HTTPS response.
- PostgreSQL backup upload to S3: successful.
- PostgreSQL restore validation: successful; 2 persistence rows verified.
- ASG: one InService instance, Healthy.
- Ansible bootstrap: completed successfully on the current EC2 instance.

## Evidence
AWS deployment screenshots are available in `AWS-Deployment-Evidence/`.

## Validation Scope
The results above reflect the tests actually executed. A dedicated TLS scan and a formal zero-downtime deployment test are not claimed as completed.

## Repository
https://github.com/shahdshawki212105139-crypto/NTI-DevOps-GP
