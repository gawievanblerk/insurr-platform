#!/bin/bash
# LocalStack AWS Services Initialization Script
# This script runs when LocalStack starts up and creates the required AWS resources

echo "🚀 Initializing AWS services in LocalStack..."

# Wait for LocalStack to be ready
sleep 10

# Set AWS CLI configuration for LocalStack
export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=us-east-1
export AWS_ENDPOINT_URL=http://localhost:4566

# Function to check if service is ready
wait_for_service() {
    local service=$1
    echo "⏳ Waiting for $service to be ready..."
    while ! awslocal $service list-buckets >/dev/null 2>&1; do
        sleep 2
    done
    echo "✅ $service is ready!"
}

# Create S3 buckets
echo "📦 Creating S3 buckets..."
awslocal s3 mb s3://insurr-documents
awslocal s3 mb s3://insurr-backups
awslocal s3 mb s3://insurr-logs

# Set bucket policies for public read on documents bucket
echo "🔐 Setting bucket policies..."
cat > /tmp/bucket-policy.json << EOF
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::insurr-documents/*"
        }
    ]
}
EOF

awslocal s3api put-bucket-policy --bucket insurr-documents --policy file:///tmp/bucket-policy.json

# Create SQS queues
echo "📬 Creating SQS queues..."
awslocal sqs create-queue --queue-name insurr-document-processing
awslocal sqs create-queue --queue-name insurr-email-notifications
awslocal sqs create-queue --queue-name insurr-sms-notifications
awslocal sqs create-queue --queue-name insurr-payment-processing

# Create SNS topics
echo "📢 Creating SNS topics..."
awslocal sns create-topic --name insurr-policy-updates
awslocal sns create-topic --name insurr-claim-notifications
awslocal sns create-topic --name insurr-payment-alerts

# Create DynamoDB tables
echo "🗄️  Creating DynamoDB tables..."
awslocal dynamodb create-table \
    --table-name insurr-user-sessions \
    --attribute-definitions \
        AttributeName=session_id,AttributeType=S \
    --key-schema \
        AttributeName=session_id,KeyType=HASH \
    --provisioned-throughput \
        ReadCapacityUnits=5,WriteCapacityUnits=5

awslocal dynamodb create-table \
    --table-name insurr-audit-logs \
    --attribute-definitions \
        AttributeName=log_id,AttributeType=S \
        AttributeName=timestamp,AttributeType=S \
    --key-schema \
        AttributeName=log_id,KeyType=HASH \
        AttributeName=timestamp,KeyType=RANGE \
    --provisioned-throughput \
        ReadCapacityUnits=5,WriteCapacityUnits=5

# Create sample Lambda function
echo "⚡ Creating Lambda functions..."
cat > /tmp/lambda-function.py << EOF
import json

def lambda_handler(event, context):
    print(f"Processing event: {event}")
    return {
        'statusCode': 200,
        'body': json.dumps({
            'message': 'Document processed successfully',
            'event': event
        })
    }
EOF

# Zip the Lambda function
cd /tmp && zip lambda-function.zip lambda-function.py

# Create Lambda function
awslocal lambda create-function \
    --function-name insurr-document-processor \
    --runtime python3.9 \
    --role arn:aws:iam::000000000000:role/lambda-role \
    --handler lambda-function.lambda_handler \
    --zip-file fileb://lambda-function.zip

# Create API Gateway
echo "🌐 Creating API Gateway..."
API_ID=$(awslocal apigateway create-rest-api --name insurr-api --query 'id' --output text)
RESOURCE_ID=$(awslocal apigateway get-resources --rest-api-id $API_ID --query 'items[0].id' --output text)

# Create a resource and method
awslocal apigateway create-resource --rest-api-id $API_ID --parent-id $RESOURCE_ID --path-part documents
NEW_RESOURCE_ID=$(awslocal apigateway get-resources --rest-api-id $API_ID --query 'items[?pathPart==`documents`].id' --output text)

awslocal apigateway put-method --rest-api-id $API_ID --resource-id $NEW_RESOURCE_ID --http-method POST --authorization-type NONE

echo "✅ LocalStack AWS services initialization completed!"
echo ""
echo "📋 Available services:"
echo "   • S3 buckets: insurr-documents, insurr-backups, insurr-logs"
echo "   • SQS queues: insurr-document-processing, insurr-email-notifications, insurr-sms-notifications, insurr-payment-processing"
echo "   • SNS topics: insurr-policy-updates, insurr-claim-notifications, insurr-payment-alerts"
echo "   • DynamoDB tables: insurr-user-sessions, insurr-audit-logs"
echo "   • Lambda functions: insurr-document-processor"
echo "   • API Gateway: insurr-api"
echo ""
echo "🌐 LocalStack Dashboard: http://localhost:4566"
echo "📊 Access services via AWS CLI with --endpoint-url=http://localhost:4566"