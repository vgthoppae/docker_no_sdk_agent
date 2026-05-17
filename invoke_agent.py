import boto3
import json, uuid

agent_core_client = boto3.client('bedrock-agentcore', region_name='us-east-1')
payload = json.dumps({
    "input": {"prompt": "Explain quantum computing in simple terms"}
})



response = agent_core_client.invoke_agent_runtime(
    agentRuntimeArn='arn:aws:bedrock-agentcore:us-east-1:770382975654:runtime/docker_no_sdk_agent-UcvbdO7eWN',
    runtimeSessionId=f'vg-session-{uuid.uuid4().hex}',  # unique per invocation
    payload=payload,
    qualifier="DEFAULT"
)

response_body = response['response'].read()
response_data = json.loads(response_body)
print("Agent Response:", response_data)