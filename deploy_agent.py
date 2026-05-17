import boto3
from botocore.exceptions import ClientError

client = boto3.client('bedrock-agentcore-control', region_name='us-east-1')

AGENT_NAME = 'docker_no_sdk_agent'
CONTAINER_URI = 'XXXXXXXXXXXX.dkr.ecr.us-east-1.amazonaws.com/docker-no-sdk-agent:latest'
ROLE_ARN = 'arn:aws:iam::XXXXXXXXXXXX:role/TypescriptExecutionRole'

artifact = {'containerConfiguration': {'containerUri': CONTAINER_URI}}
network = {"networkMode": "PUBLIC"}
lifecycle = {'idleRuntimeSessionTimeout': 300, 'maxLifetime': 1800}

# Find existing runtime
existing_id = None
paginator = client.get_paginator('list_agent_runtimes') if hasattr(client, 'get_paginator') else None
runtimes = client.list_agent_runtimes().get('agentRuntimes', [])
for r in runtimes:
    if r['agentRuntimeName'] == AGENT_NAME:
        existing_id = r['agentRuntimeId']
        break

if existing_id:
    response = client.update_agent_runtime(
        agentRuntimeId=existing_id,
        agentRuntimeArtifact=artifact,
        networkConfiguration=network,
        roleArn=ROLE_ARN,
        lifecycleConfiguration=lifecycle,
    )
    print(f"Agent Runtime updated successfully!")
else:
    response = client.create_agent_runtime(
        agentRuntimeName=AGENT_NAME,
        agentRuntimeArtifact=artifact,
        networkConfiguration=network,
        roleArn=ROLE_ARN,
        lifecycleConfiguration=lifecycle,
    )
    print(f"Agent Runtime created successfully!")

print(f"Agent Runtime ARN: {response['agentRuntimeArn']}")
print(f"Status: {response['status']}")