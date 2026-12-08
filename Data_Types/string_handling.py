arn = "arn:aws:s3:::my_bucket/my_object"

print(arn.split("/"))  # Output: ['arn:aws:s3:::my_bucket', 'my_object']
print(arn.split("/")[1])  # Output: my_object
print(arn.split("/")[0])   # Output: arn:aws:s3:::my_bucket
print(arn.upper())  # Output: ARN:AWS:S3:::MY_BUCKET/MY_OBJECT
print(arn.lower())  # Output: arn:aws:s3:::my_bucket/my_object
print(arn.replace("my_object", "new_object"))  # Output: arn:aws:s3:::my_bucket/new_object
print(arn.startswith("arn:aws"))  # Output: True
print(arn.endswith("my_object"))  # Output: True
print(arn.find("s3"))  # Output: 8
print(len(arn))  # Output: 35