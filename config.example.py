# Copy this file to config.py and fill in your own values.
# config.py is in .gitignore. Never commit real keys.

aws_access_key = "YOUR_AWS_ACCESS_KEY_ID"
aws_secret = "YOUR_AWS_SECRET_ACCESS_KEY"
aws_bucket = "your-s3-bucket-name"

app_secret_key = "a-long-random-string"

# app.py builds the URI as: "postgresql://" + username + pwd + endpoint_port
database_username = "dbuser:"
database_pwd = "dbpassword@"
database_endpoint_port = "your-db.xxxxxx.us-east-1.rds.amazonaws.com:5432/postgres"
