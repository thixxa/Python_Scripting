import boto3

client = boto3.client('s3')     # Create an S3 client

response = client.create_bucket(        # Create a new S3 bucket
    Bucket = 'thisanda-prasanjana-2026-learning'
) 

response = client.delete_bucket(        # Delete the S3 bucket
    Bucket = 'thisanda-prasanjana-2026-learning'
) 