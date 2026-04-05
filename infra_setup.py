import boto3
import logging

# Setup Logging so it looks professional in the terminal
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def deploy_infrastructure():
    ec2 = boto3.client('ec2', region_name='us-east-1')
    
    logger.info("🚀 Starting Enterprise Infrastructure Deployment...")

    # 1. Create VPC (Your private cloud island)
    vpc = ec2.create_vpc(CidrBlock='10.0.0.0/16')
    vpc_id = vpc['Vpc']['VpcId']
    ec2.create_tags(Resources=[vpc_id], Tags=[{'Key': 'Name', 'Value': 'Production-VPC'}])
    logger.info(f"✅ Created VPC: {vpc_id}")

    # 2. Create Public Subnet (For Web Tier)
    public_sub = ec2.create_subnet(VpcId=vpc_id, CidrBlock='10.0.1.0/24')
    logger.info(f"✅ Created Public Subnet: {public_sub['Subnet']['SubnetId']}")

    # 3. Create Private Subnet (For Database Tier - Isolated)
    private_sub = ec2.create_subnet(VpcId=vpc_id, CidrBlock='10.0.2.0/24')
    logger.info(f"✅ Created Private Subnet: {private_sub['Subnet']['SubnetId']}")

    # 4. Create Security Group (The Firewall)
    sg = ec2.create_security_group(
        GroupName='AppTraffic-SG',
        Description='Allow Secure HTTPS Traffic',
        VpcId=vpc_id
    )
    sg_id = sg['GroupId']

    # 5. Security Rule: Allow Port 443 (HTTPS) only
    ec2.authorize_security_group_ingress(
        GroupId=sg_id,
        IpPermissions=[{
            'IpProtocol': 'tcp',
            'FromPort': 443,
            'ToPort': 443,
            'IpRanges': [{'CidrIp': '0.0.0.0/0'}]
        }]
    )
    logger.info("✅ Security Group configured: Port 443 (HTTPS) Enabled.")
    logger.info("🌟 Deployment Script Finished Successfully.")

if __name__ == "__main__":
    # This block handles the case where you don't have AWS keys set up yet
    try:
        deploy_infrastructure()
    except Exception as e:
        logger.error(f"Execution Failed: {e}")
        print("\n📝 NOTE: To run this for real, you need an AWS Account and 'aws configure' set up.")