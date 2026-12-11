
flowchart TB
    Internet((Internet))
    ALB["Application Load Balancer<br/>HTTPS 443<br/>HTTP 80 → HTTPS Redirect"]

    subgraph VPC["AWS VPC - nti-devops-vpc-vpc"]
        subgraph Public["Public Subnets"]
            PUB1["Public Subnet - AZ 1a"]
            NAT["NAT Gateway"]
        end

        subgraph Private["Private Subnets"]
            subgraph AZ1["Availability Zone 1a"]
                EC2A["EC2 Instance<br/>Docker + Nginx + Flask"]
            end

            subgraph AZ2["Availability Zone 1b"]
                EC2B["EC2 Instance<br/>Docker + Nginx + Flask"]
            end

            RDS[("Amazon RDS<br/>PostgreSQL")]
        end

        ASG["Auto Scaling Group<br/>Min: 1 | Desired: 1 | Max: 2"]
        TG["Target Group<br/>Health Check: /healthz"]
    end

    ECR[("Amazon ECR<br/>nti-app")]
    SM[("AWS Secrets Manager")]
    GitHub["GitHub Repository"]

    Internet --> ALB
    ALB --> TG
    TG --> EC2A
    TG --> EC2B
    ASG -. manages .-> EC2A
    ASG -. manages .-> EC2B

    EC2A --> RDS
    EC2B --> RDS

    EC2A --> SM
    EC2B --> SM
    EC2A --> ECR
    EC2B --> ECR

    EC2A --> NAT
    EC2B --> NAT
    NAT --> Internet

    GitHub -. source code .-> ECR
