import json 

import boto3

from datetime import datetime



ec2 = boto3.client('ec2')

s3 = boto3.client('s3')

sns = boto3.client('sns')



BUCKET_NAME = "premnayan14-aws-sg-compliance-reports"

TOPIC_ARN = "arn:aws:sns:ap-south-1:939244404301:aws-sg-compliance-alerts"



def lambda_handler(event, context):



    report = []



    response = ec2.describe_security_groups()



    for sg in response['SecurityGroups']:



        for rule in sg['IpPermissions']:

            from_port = rule.get('FromPort')



            for ip in rule.get('IpRanges', []):

                cidr = ip.get('CidrIp')



                if cidr == "0.0.0.0/0" and from_port in [22,3389]:



                    report.append({

                        "SecurityGroup": sg["GroupName"],

                        "GroupId": sg["GroupId"],

                        "Port": from_port,

                        "Source": cidr

                    })



    file_name = f"report-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"



    s3.put_object(

        Bucket=BUCKET_NAME,

        Key=file_name,

        Body=json.dumps(report, indent=4)

    )



    sns.publish(

        TopicArn=TOPIC_ARN,

        Subject="Security Group Compliance Report",

        Message=f"Compliance check completed.\n\nViolations Found: {len(report)}\n\nReport: {file_name}"

    )



    return {

        "statusCode":200,

        "body":"Completed"

    }
