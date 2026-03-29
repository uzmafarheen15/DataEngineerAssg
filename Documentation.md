DOCUMENTATION.md

1. Overview
   This tool is a Python-based ETL (Extract, Transform, Load) pipeline designed to consume messages from an AWS SQS queue, transform varied JSON structures into a unified format, and persist the data into a PostgreSQL database. The environment is fully containerized using Docker and Localstack to ensure reproducibility.

2. Technical Stack
   Language: Python 3.12+

Infrastructure: Docker, Docker Compose, Localstack (Mock AWS)

Database: PostgreSQL 15

Libraries:

boto3: AWS SDK for Python to interface with SQS.

psycopg2-binary: PostgreSQL adapter for database operations.

3. Design Decisions
   Choice of Language (Python): Python was chosen due to its extensive library support for data engineering tasks and its native ability to handle complex, nested JSON structures efficiently.

Choice of Database (PostgreSQL): While the input is semi-structured JSON, the requirement to "convert events to a defined structure" is best served by a relational database. PostgreSQL provides strong data integrity and is widely used in production data pipelines.

Unified Schema Strategy: The SQS queue contains two different message types (Routes and Locations). I implemented a "Flattening" strategy where nested arrays are broken down into individual rows in a single table, making the data immediately queryable for analytics.

Idempotency & Reliability: Each message is only deleted from the SQS queue after a successful database commit. If an error occurs during processing, the transaction is rolled back, and the message remains in the queue for retry.

4. Installation & Setup
   Prerequisites

Docker Desktop installed and running.

Python 3 installed on your local machine.

Build Instructions

Start Infrastructure:

Bash
docker-compose up -d
Install Dependencies:

Bash
pip install boto3 psycopg2-binary 5. How to Run the Tool
You can run the entire pipeline using the provided run.sh script, or manually follow these steps:

Generate Mock Data:

Bash
AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test go run message_generator.go
(Note: On macOS, you can also use ./message-generators/darwin if pre-built).

Run the ETL Job:

Bash
python3 etl_job.py
Verify Data:
Check the database contents via terminal:

Bash
docker exec -it data-engineer-assignment-db-1 psql -U postgres -d sqs_data -c "SELECT \* FROM processed_messages;" 6. Challenges & Solutions
Localstack Versioning: Recent Localstack updates require explicit account acknowledgement. I resolved this by adding LOCALSTACK_ACKNOWLEDGE_ACCOUNT_REQUIREMENT=1 to the environment variables.

Schema Evolution: Handling two different data shapes (route vs locations) in one table. I designed a flexible table schema with nullable columns that accommodate both types while maintaining a common user_id and email reference.

Malformed Data: The message_generator intentionally sends malformed JSON. I implemented a try-except block to catch JSONDecodeError, allowing the pipeline to skip bad records and continue processing valid ones.
