import boto3
from datetime import datetime, timedelta

# AWS clients
ec2 = boto3.client('ec2')
cloudwatch = boto3.client('cloudwatch')
sns = boto3.client('sns')

# Replace with your values
INSTANCE_ID = 'i-xxxxxxxxxxxxxxxxx'
SNS_TOPIC_ARN = 'arn:aws:sns:ap-south-1:xxxxxx:your-topic'

def lambda_handler(event, context):
    try:
        # Get CPU metrics (last 10 minutes)
        metrics = cloudwatch.get_metric_statistics(
            Namespace='AWS/EC2',
            MetricName='CPUUtilization',
            Dimensions=[{'Name': 'InstanceId', 'Value': INSTANCE_ID}],
            StartTime=datetime.utcnow() - timedelta(minutes=10),
            EndTime=datetime.utcnow(),
            Period=300,
            Statistics=['Average']
        )

        if metrics['Datapoints']:
            # Get latest datapoint
            latest = sorted(metrics['Datapoints'], key=lambda x: x['Timestamp'])[-1]
            cpu = latest['Average']

            print(f"CPU Usage: {cpu}")

            if cpu < 5:
                print("Low CPU detected. Stopping instance...")

                # Stop EC2
                ec2.stop_instances(InstanceIds=[INSTANCE_ID])

                # Send SNS notification
                sns.publish(
                    TopicArn=SNS_TOPIC_ARN,
                    Message=f'EC2 stopped due to low CPU usage: {cpu}%',
                    Subject='Auto Shutdown Alert'
                )
            else:
                print("CPU is normal. No action taken.")

        else:
            print("No CPU data available.")

    except Exception as e:
        print(f"Error: {str(e)}")



change this value according to you
INSTANCE_ID = 'i-xxxxxxxxxxxxxxxxx'
SNS_TOPIC_ARN = 'arn:aws:sns:ap-south-1:xxxxxx:your-topic'