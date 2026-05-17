import boto3
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--name', default='docker_no_sdk_agent', help='Agent runtime name to delete')
args = parser.parse_args()

client = boto3.client('bedrock-agentcore-control', region_name='us-east-1')

runtimes = client.list_agent_runtimes().get('agentRuntimes', [])
agent_id = next((r['agentRuntimeId'] for r in runtimes if r['agentRuntimeName'] == args.name), None)

if not agent_id:
    print(f"No agent runtime named '{args.name}' found.")
else:
    client.delete_agent_runtime(agentRuntimeId=agent_id)
    print(f"Deleted agent runtime: {agent_id}")
