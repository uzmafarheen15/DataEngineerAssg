import boto3
import json

# Configuration for Localstack
SQS_ENDPOINT = "http://localhost:4566"
QUEUE_URL = "http://localhost:4566/000000000000/test-queue"
REGION = "ap-south-1"

# Initialize SQS client with dummy credentials
sqs = boto3.client(
    'sqs',
    endpoint_url=SQS_ENDPOINT,
    region_name=REGION,
    aws_access_key_id='test',
    aws_secret_access_key='test'
)

def process_messages():
    print("Starting ETL Job...")
    
    while True:
        # 1. EXTRACT: Receive messages
        response = sqs.receive_message(
            QueueUrl=QUEUE_URL,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=5
        )

        messages = response.get('Messages', [])
        if not messages:
            print("No more messages in queue. Exiting...")
            break

        for msg in messages:
            receipt_handle = msg['ReceiptHandle']
            try:
                body = json.loads(msg['Body'])
                
                # 2. TRANSFORM: Handle different schemas
                user_id = body.get('id')
                email = body.get('mail')
                
                if 'route' in body:
                    print(f"Processing Route data for User {user_id}")
                    # Logic for Route-based messages
                    for leg in body['route']:
                        print(f"  -> From {leg['from']} to {leg['to']}")
                
                elif 'locations' in body:
                    print(f"Processing Location data for User {user_id}")
                    # Logic for Location-based messages
                    for loc in body['locations']:
                        print(f"  -> At {loc['location']} at {loc['timestamp']}")
                
                # 3. LOAD: (Placeholder for Database Insert)
                # self.save_to_db(body)

                # 4. DELETE: Remove from queue after successful processing
                sqs.delete_message(QueueUrl=QUEUE_URL, ReceiptHandle=receipt_handle)
                print(f"Successfully processed and deleted message {user_id}")

            except json.JSONDecodeError:
                print("Skipping malformed message...")
                # In a real scenario, move this to a Dead Letter Queue (DLQ)
                sqs.delete_message(QueueUrl=QUEUE_URL, ReceiptHandle=receipt_handle)

if __name__ == "__main__":
    process_messages()