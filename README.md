# Cloud Image Repository

A Flask web app for uploading, storing, and sharing images. Images live in AWS S3. User accounts and image metadata live in PostgreSQL on AWS RDS.

**Stack:** Python · Flask · Flask-Login · Flask-SQLAlchemy · AWS S3 (boto3) · AWS RDS (PostgreSQL)

> The hosted demo (ratantej.pythonanywhere.com) is offline. The screenshots below show the app running.

<img width="1851" alt="Dashboard" src="https://user-images.githubusercontent.com/70780442/150273910-0bcb07cf-0f96-4ebe-9f60-e0bbe12827ae.png">

## Features

- Sign up, log in, and log out with Flask-Login sessions
- Passwords salted and hashed with Werkzeug
- Upload many images at once, straight to S3
- Each upload is **public** (visible to every user) or **private** (only you)
- Images are served through short-lived S3 presigned URLs (60 seconds), so the bucket stays private
- Users can delete only their own images

## How it works

```
Browser ──> Flask app ──> S3 bucket      (image files)
                     └──> RDS Postgres   (users, image ownership, public index)
```

- `User` stores credentials and a list of the user's S3 object keys.
- `PublicImages` indexes the keys that are visible to everyone.
- On view, the app asks S3 for a presigned URL per image instead of exposing the bucket.

## Run it locally

You need an S3 bucket and a PostgreSQL database (RDS or local).

```bash
git clone https://github.com/ratantejmadan/cloud-image-repository.git
cd cloud-image-repository
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp config.example.py config.py   # then fill in your keys and DB details
python app.py
```

`config.py` is in `.gitignore`, so your keys stay out of git.

## Screenshots

**Sign up**

<img width="1851" alt="Sign up" src="https://user-images.githubusercontent.com/70780442/150272868-3983baaa-cc96-4efb-bbe4-d529b589b5ff.png">

**Upload: pick images and choose public or private**

<img width="1851" alt="Upload" src="https://user-images.githubusercontent.com/70780442/150274326-e0dff8a7-98ec-4076-ab4e-76e14cd929f5.png">

**Your uploads, with download and delete**

<img width="1851" alt="Manage uploads" src="https://user-images.githubusercontent.com/70780442/150274692-874d14e4-1858-4c84-af5f-50f87c256c4b.png">

**Public gallery**

![Public images](https://user-images.githubusercontent.com/70780442/150275317-5c41cac3-81a4-4672-bb6c-741264996e92.jpg)

**Backend: S3 bucket and RDS database**

<img width="1802" alt="S3 bucket" src="https://user-images.githubusercontent.com/70780442/150275729-74861073-8db2-4db2-8bcf-eaa0d4338aa1.png">

<img width="1802" alt="RDS database" src="https://user-images.githubusercontent.com/70780442/150275839-ac05a10e-9645-4698-962d-5fb4a1077ebc.png">
