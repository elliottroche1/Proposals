import os
import sys
import boto3
from botocore.config import Config

BUCKET = os.environ.get('R2_BUCKET', 'proposal-videos')
ACCESS_KEY = os.environ.get('R2_ACCESS_KEY_ID')
SECRET_KEY = os.environ.get('R2_SECRET_ACCESS_KEY')
ACCOUNT_ID = os.environ.get('R2_ACCOUNT_ID')

if not ACCESS_KEY or not SECRET_KEY or not ACCOUNT_ID:
    print('Missing required environment variables: R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_ACCOUNT_ID')
    sys.exit(1)

endpoint_url = f'https://{ACCOUNT_ID}.r2.cloudflarestorage.com'

session = boto3.session.Session(
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
)

s3 = session.resource(
    's3',
    endpoint_url=endpoint_url,
    config=Config(signature_version='s3v4'),
)

bucket = s3.Bucket(BUCKET)

files = [
    'share-doc.mp4',
    'agentio-ng-hype-toronto.mp4',
    'agentio-risk-superteam.mp4',
    'agentio-ng-motion.mp4',
    'agentio-ng-teamstory-adam.mp4',
]

for filename in files:
    path = os.path.join(os.path.dirname(__file__), 'logos', filename)
    if not os.path.isfile(path):
        print(f'Skipping missing file: {filename}')
        continue
    print(f'Uploading {filename}...')
    bucket.upload_file(path, filename)
    print(f'Uploaded {filename}')

print('Done.')
