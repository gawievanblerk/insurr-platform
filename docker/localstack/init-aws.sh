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
awslocal s3 mb s3://kga-insurance-documents
awslocal s3 mb s3://kga-insurance-backups
awslocal s3 mb s3://kga-insurance-logs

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
            "Resource": "arn:aws:s3:::kga-insurance-documents/*"
        }
    ]
}
EOF

awslocal s3api put-bucket-policy --bucket kga-insurance-documents --policy file:///tmp/bucket-policy.json

# Create SQS queues
echo "📬 Creating SQS queues..."
awslocal sqs create-queue --queue-name kga-document-processing
awslocal sqs create-queue --queue-name kga-email-notifications
awslocal sqs create-queue --queue-name kga-sms-notifications
awslocal sqs create-queue --queue-name kga-payment-processing

# Create SNS topics
echo "📢 Creating SNS topics..."
awslocal sns create-topic --name kga-policy-updates
awslocal sns create-topic --name kga-claim-notifications
awslocal sns create-topic --name kga-payment-alerts

# Create DynamoDB tables
echo "🗄️  Creating DynamoDB tables..."
awslocal dynamodb create-table \
    --table-name kga-user-sessions \
    --attribute-definitions \
        AttributeName=session_id,AttributeType=S \
    --key-schema \
        AttributeName=session_id,KeyType=HASH \
    --provisioned-throughput \
        ReadCapacityUnits=5,WriteCapacityUnits=5

awslocal dynamodb create-table \
    --table-name kga-audit-logs \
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
    --function-name kga-document-processor \
    --runtime python3.9 \
    --role arn:aws:iam::000000000000:role/lambda-role \
    --handler lambda-function.lambda_handler \
    --zip-file fileb://lambda-function.zip

# Create API Gateway
echo "🌐 Creating API Gateway..."
API_ID=$(awslocal apigateway create-rest-api --name kga-insurance-api --query 'id' --output text)
RESOURCE_ID=$(awslocal apigateway get-resources --rest-api-id $API_ID --query 'items[0].id' --output text)

# Create a resource and method
awslocal apigateway create-resource --rest-api-id $API_ID --parent-id $RESOURCE_ID --path-part documents
NEW_RESOURCE_ID=$(awslocal apigateway get-resources --rest-api-id $API_ID --query 'items[?pathPart==`documents`].id' --output text)

awslocal apigateway put-method --rest-api-id $API_ID --resource-id $NEW_RESOURCE_ID --http-method POST --authorization-type NONE

echo "✅ LocalStack AWS services initialization completed!"
echo ""
echo "📋 Available services:"
echo "   • S3 buckets: kga-insurance-documents, kga-insurance-backups, kga-insurance-logs"
echo "   • SQS queues: kga-document-processing, kga-email-notifications, kga-sms-notifications, kga-payment-processing"
echo "   • SNS topics: kga-policy-updates, kga-claim-notifications, kga-payment-alerts"
echo "   • DynamoDB tables: kga-user-sessions, kga-audit-logs"
echo "   • Lambda functions: kga-document-processor"
echo "   • API Gateway: kga-insurance-api"
echo ""
echo "🌐 LocalStack Dashboard: http://localhost:4566"
echo "📊 Access services via AWS CLI with --endpoint-url=http://localhost:4566"