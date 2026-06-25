# 🚀 AWS Serverless To-Do App

A fully serverless CRUD (Create, Read, Update, Delete) To-Do application built using Amazon Web Services.

The application allows users to create, view, update, and delete tasks through a responsive web interface while using a completely serverless backend.

---

## 🌐 Live Demo

https://d1kskloi353wqj.cloudfront.net

---

## 📸 Live Demo

![Live Demo](screenshots/live-demo.png)

---

## ☁️ Cloud Architecture

![Architecture](screenshots/cloud-architecture.png)

---

## 🏗️ Architecture

Frontend (HTML/CSS/JavaScript)
        │
        ▼
Amazon CloudFront
        │
        ▼
Amazon S3 Static Website
        │
        ▼
Amazon API Gateway
        │
        ▼
AWS Lambda Functions
        │
        ▼
Amazon DynamoDB

---

## ✨ Features

- Create tasks
- View tasks
- Update existing tasks
- Delete tasks
- Responsive user interface
- Fully serverless architecture
- RESTful API
- CloudFront CDN deployment

---

## 🛠️ AWS Services Used

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon S3
- Amazon CloudFront

---

## 💻 Technologies

- HTML
- CSS
- JavaScript
- Python
- Boto3
- AWS SDK

---

## 📂 Project Structure

```

Cloud_Computing/
│
├── backend/
│ ├── CreateTask.py
│ ├── GetTask.py
│ ├── UpdateTask.py
│ └── DeleteTask.py
│
├── frontend/
│ └── index.html
│
├── screenshots/
│ ├── aws-console.png
│ ├── api-gateway.png
│ ├── dynamodb.png
│ ├── lambda.png
│ ├── amazon-s3.png
│ ├── cloudfront.png
│ ├── live-demo.png
│ └── cloud-architecture.png
│
├── README.md
└── .gitignore

```

---

## 📷 AWS Console Screenshots

### AWS Lambda

![Lambda](screenshots/lambda.png)

### API Gateway

![API Gateway](screenshots/api-gateway.png)

### DynamoDB

![DynamoDB](screenshots/dynamodb.png)

### Amazon S3

![S3](screenshots/amazon-s3.png)

### CloudFront

![CloudFront](screenshots/cloudfront.png)

---

## 📌 Future Improvements

- User Authentication with Amazon Cognito
- Task Categories
- Due Dates
- Notifications
- Dark Mode
- Docker Deployment
- Infrastructure as Code using Terraform

---

## 👩‍💻 Author

**Niharika Janardhan Konduru**

LinkedIn:
https://www.linkedin.com/in/niharika-janardhan-konduru/
