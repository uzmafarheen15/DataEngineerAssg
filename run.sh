#!/bin/bash
docker compose up -d
sleep 10 # Wait for services to be ready
AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test go run message_generator.go
python3 etl_job.py