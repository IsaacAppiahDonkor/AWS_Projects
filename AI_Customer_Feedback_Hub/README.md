# AWS_Projects
☁️ Cloud Feedback Analytics Platform
A fully serverless customer feedback analytics platform built on AWS that collects customer feedback, performs AI-powered sentiment analysis, extracts key entities, stores data in DynamoDB, and visualizes business insights through an interactive analytics dashboard.

📖 Overview
The Cloud Feedback Analytics Platform is an end-to-end AWS serverless application designed to demonstrate modern cloud engineering practices.
Customers submit feedback through a responsive web application hosted on Amazon S3. The application sends requests to Amazon API Gateway, which triggers AWS Lambda functions to analyze customer feedback using Amazon Comprehend before storing the results in Amazon DynamoDB.
A second Lambda function exposes analytics through a REST API, powering an interactive dashboard with real-time charts and customer insights.

🚀 Features
Responsive customer feedback form
AWS Lambda serverless backend
Amazon Comprehend sentiment analysis
Named Entity Recognition (NER)
Amazon DynamoDB data storage
REST API with Amazon API Gateway
Interactive analytics dashboard
Real-time KPI metrics
Sentiment visualization
Top entity analysis
Customer feedback history
CORS-enabled APIs
Fully serverless architecture
Mobile-friendly UI

🏗️ Architecture
                   Customer

                       │

                       ▼

        Amazon S3 Static Website Hosting

                       │

                       ▼

              Amazon API Gateway

                │            │

                ▼            ▼

      Submit Feedback      Dashboard API

          Lambda              Lambda

                │

                ▼

        Amazon Comprehend

      • Sentiment Analysis

      • Entity Detection

                │

                ▼

          Amazon DynamoDB

                │

                ▼

        Analytics Dashboard


☁️ AWS Services Used
Service
Purpose
Amazon S3
Static website hosting
API Gateway
REST API
AWS Lambda
Backend compute
Amazon DynamoDB
NoSQL database
Amazon Comprehend
AI sentiment & entity extraction
IAM
Secure permissions
CloudWatch
Monitoring & logging


📊 Dashboard Features
The analytics dashboard includes:
Total Feedback
Average Rating
Positive Feedback Percentage
Sentiment Distribution
Top Mentioned Entities
Customer Feedback Table
Responsive Charts (Chart.js)

🛠️ Tech Stack
Frontend
HTML5
CSS3
JavaScript (ES6)
Chart.js
Backend
Python 3.x
AWS Lambda
Amazon Comprehend
Amazon DynamoDB
API Gateway

📂 Project Structure
cloud-feedback-platform/

│

├── index.html                 # Customer feedback form

├── dashboard.html             # Analytics dashboard

│

├── lambda/

│   ├── submit_feedback.py     # Handles feedback submission

│   └── dashboard_stats.py     # Dashboard analytics endpoint

│

├── screenshots/

│   ├── feedback-form.png

│   ├── dashboard.png

│

├── README.md

└── architecture.png


⚙️ Deployment
1. Clone the repository
git clone https://github.com/IsaacAppiahDonko/cloud-feedback-platform.git


2. Create DynamoDB Table
Table Name
cloudwithiclever-feedback

Partition Key
feedback_id


3. Deploy Lambda Functions
Deploy:
Submit Feedback Lambda
Dashboard Statistics Lambda
Attach IAM permissions for:
DynamoDB
Amazon Comprehend
CloudWatch Logs

4. Configure API Gateway
Create endpoints
POST /feedback

GET /stats

Enable CORS and deploy the API.

5. Host Frontend
Upload:
index.html
dashboard.html
to an S3 bucket configured for Static Website Hosting.

📡 API Endpoints
Submit Feedback
POST /feedback

Example Request
{
  "name": "John Doe",
  "email": "john@example.com",
  "message": "Excellent cloud platform!",
  "rating": 5
}


Get Dashboard Statistics
GET /stats

Example Response
{
  "summary": {
    "totalFeedback": 25,
    "averageRating": 4.6,
    "positivePercentage": 88
  },
  "sentiments": {
    "POSITIVE": 20,
    "NEUTRAL": 3,
    "NEGATIVE": 2
  },
  "topEntities": {
    "AWS": 10,
    "Lambda": 7,
    "Cloud": 5
  }
}


📈 Example Workflow
User submits feedback.
API Gateway invokes the Feedback Lambda.
Lambda analyzes sentiment with Amazon Comprehend.
Entities are extracted.
Results are stored in DynamoDB.
Dashboard Lambda retrieves analytics.
Dashboard renders live charts using Chart.js.

📸 Screenshots
Customer Feedback Form


Analytics Dashboard


🔒 Security
Least privilege IAM roles
Serverless architecture
CORS enabled
Input validation
Secure API Gateway integration
Managed AWS services

📚 Key Learning Outcomes
Through this project I gained hands-on experience with:
Designing serverless architectures
Building RESTful APIs
Event-driven application development
Integrating AI services with Amazon Comprehend
Working with NoSQL databases
Building interactive dashboards
Deploying static websites on Amazon S3
Cloud security best practices
AWS IAM permission management

🚀 Future Improvements
Amazon Cognito authentication
CloudFront CDN
Custom domain with Route 53
Email notifications with Amazon SES
CSV/PDF report export
Advanced analytics
Filtering and search
Pagination
Real-time updates using WebSockets

👨‍💻 Author
Isaac Appiah Donkor
AWS Cloud Engineer | Cloud Security | Cybersecurity | DevOps | Linux | Blockchain & Web3 Security | Generative AI & Prompt Engineering 
Portfolio: https://l1nq.com/iu1toum
LinkedIn: www.linkedin.com/in/appiahdonkorisaac
GitHub: https://github.com/IsaacAppiahDonkor/AWS_Projects.git

🙏 Acknowledgements
Special thanks to Shadrack Darku and the CloudWithShad community for providing the mentorship, guidance, and hands-on cloud engineering experience that inspired and supported the development of this project.

⭐ Support
If you found this project helpful, consider giving it a ⭐ Star on GitHub. It helps others discover the project and supports continued development.


