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
mc mb minio/kga-insurance-documents --ignore-existing
mc mb minio/kga-insurance-backups --ignore-existing
mc mb minio/kga-insurance-logs --ignore-existing
mc mb minio/kga-policy-documents --ignore-existing
mc mb minio/kga-claim-documents --ignore-existing
mc mb minio/kga-user-avatars --ignore-existing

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
            "Resource": ["arn:aws:s3:::kga-insurance-documents/*"]
        }
    ]
}
EOF

mc policy set-json /tmp/documents-policy.json minio/kga-insurance-documents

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
            "Resource": ["arn:aws:s3:::kga-user-avatars/*"]
        }
    ]
}
EOF

mc policy set-json /tmp/avatars-policy.json minio/kga-user-avatars

echo "📁 Creating folder structure..."

# Create folder structure in buckets
mc cp /dev/null minio/kga-policy-documents/.keep
mc cp /dev/null minio/kga-claim-documents/.keep
mc cp /dev/null minio/kga-insurance-documents/policies/.keep
mc cp /dev/null minio/kga-insurance-documents/claims/.keep
mc cp /dev/null minio/kga-insurance-documents/user-uploads/.keep
mc cp /dev/null minio/kga-insurance-backups/daily/.keep
mc cp /dev/null minio/kga-insurance-backups/weekly/.keep
mc cp /dev/null minio/kga-insurance-logs/application/.keep
mc cp /dev/null minio/kga-insurance-logs/audit/.keep

echo "✅ MinIO initialization completed!"
echo ""
echo "📋 Available buckets:"
echo "   • kga-insurance-documents (public read)"
echo "   • kga-policy-documents (private)"
echo "   • kga-claim-documents (private)"
echo "   • kga-user-avatars (public read)"
echo "   • kga-insurance-backups (private)"
echo "   • kga-insurance-logs (private)"
echo ""
echo "🌐 MinIO Console: http://localhost:9001"
echo "📊 MinIO API: http://localhost:9000"
echo "🔑 Credentials: minioadmin / minioadmin123"