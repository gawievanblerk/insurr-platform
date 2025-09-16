#!/bin/bash
# MinIO S3-Compatible Storage Initialization Script
# This script creates the required buckets and sets up policies

echo "🚀 Initializing MinIO S3-compatible storage..."

# Wait for MinIO to be ready
sleep 15

# Configure MinIO client
mc alias set minio http://minio:9000 minioadmin minioadmin123

echo "📦 Creating S3 buckets..."

# Create buckets
mc mb minio/insurr-documents --ignore-existing
mc mb minio/insurr-backups --ignore-existing
mc mb minio/insurr-logs --ignore-existing
mc mb minio/insurr-policy-documents --ignore-existing
mc mb minio/insurr-claim-documents --ignore-existing
mc mb minio/insurr-user-avatars --ignore-existing

echo "🔐 Setting bucket policies..."

# Set policy for public read on documents bucket
cat > /tmp/documents-policy.json << EOF
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": ["*"]
            },
            "Action": ["s3:GetObject"],
            "Resource": ["arn:aws:s3:::insurr-documents/*"]
        }
    ]
}
EOF

mc policy set-json /tmp/documents-policy.json minio/insurr-documents

# Set policy for user avatars (public read)
cat > /tmp/avatars-policy.json << EOF
{
    "Version": "2012-10-17", 
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": ["*"]
            },
            "Action": ["s3:GetObject"],
            "Resource": ["arn:aws:s3:::insurr-user-avatars/*"]
        }
    ]
}
EOF

mc policy set-json /tmp/avatars-policy.json minio/insurr-user-avatars

echo "📁 Creating folder structure..."

# Create folder structure in buckets
mc cp /dev/null minio/insurr-policy-documents/.keep
mc cp /dev/null minio/insurr-claim-documents/.keep
mc cp /dev/null minio/insurr-documents/policies/.keep
mc cp /dev/null minio/insurr-documents/claims/.keep
mc cp /dev/null minio/insurr-documents/user-uploads/.keep
mc cp /dev/null minio/insurr-backups/daily/.keep
mc cp /dev/null minio/insurr-backups/weekly/.keep
mc cp /dev/null minio/insurr-logs/application/.keep
mc cp /dev/null minio/insurr-logs/audit/.keep

echo "✅ MinIO initialization completed!"
echo ""
echo "📋 Available buckets:"
echo "   • insurr-documents (public read)"
echo "   • insurr-policy-documents (private)"
echo "   • insurr-claim-documents (private)"
echo "   • insurr-user-avatars (public read)"
echo "   • insurr-backups (private)"
echo "   • insurr-logs (private)"
echo ""
echo "🌐 MinIO Console: http://localhost:9001"
echo "📊 MinIO API: http://localhost:9000"
echo "🔑 Credentials: minioadmin / minioadmin123"