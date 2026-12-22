# Task 3 - Final Delivery

## Overview
Task 3 implements automated application deployment and infrastructure configuration using Ansible on AWS.

## Implementation
- Automated server configuration using Ansible roles and playbooks.
- Configured Docker application deployment.
- Configured NGINX with HTTPS and HTTP-to-HTTPS redirection.
- Applied Ansible idempotency improvements.
- Configured PostgreSQL backup automation.
- Uploaded database backups to Amazon S3.
- Configured scheduled daily backups and S3 lifecycle retention.
- Implemented and validated database restore procedure.
- Configured AWS Auto Scaling Group and Application Load Balancer integration.

## Validation Results
- Ansible Lint: 0 failures, 0 warnings.
- Ansible idempotency: second run completed with changed=0.
- Application container: healthy.
- HTTPS health endpoint: HTTP 200.
- HTTP endpoint: HTTP 301 redirect.
- PostgreSQL backup upload: successful.
- PostgreSQL restore validation: successful; 2 persistence rows verified.
- ASG: one InService instance, Healthy.
- ALB HTTPS health check: HTTP 200.

## Evidence
AWS deployment screenshots are available in `AWS-Deployment-Evidence/`.

## Repository
https://github.com/shahdshawki212105139-crypto/NTI-DevOps-GP
