# CloudArmor IaC (Infrastructure as Code)

Enterprise-grade AWS infrastructure automation using **Python Boto3**.

## Architecture Highlights
- **VPC Isolation:** Custom 10.0.0.0/16 network.
- **Multi-Tier Subnets:** Logical separation of Public (Web) and Private (DB) resources.
- **Hardened Security:** Security Groups enforcing HTTPS-only (Port 443) ingress.
- **Automation:** Programmatic resource tagging for inventory management.

## How to Deploy
1. `pip install boto3`
2. `aws configure` (Enter your AWS Access Keys)
3. `python infra_setup.py`