Cloud Run + Cloud SQL Demo

This project demonstrates how to deploy a simple Python web application on Google Cloud Run that connects to a Cloud SQL (PostgreSQL) database. It includes a visitor counter stored in the database and a database health check endpoint.



Features

Serverless Deployment: Runs on Google Cloud Run with automatic scaling.

Database Integration: Connects securely to a PostgreSQL instance on Cloud SQL.

Visitor Counter: Increments a counter every time the root URL (/) is accessed.

Health Check Endpoint: Verifies that the Cloud Run service can reach the database (/dbtest).



Endpoints

GET / → Returns the number of visitors (stored in DB).

{
  "visitors": 3
}

GET /dbtest → Returns the current timestamp from the database, useful for testing connection health.

{
  "db_time": "2025-09-16 15:58:38.055583+00:00",
  "status": "success"
}




Project Structure
cloud_run_project/
├── app.py              # Flask app with visitor counter + DB test route
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container build config
└── README.md           # Project documentation



Deployment Steps

Build the container image:

gcloud builds submit --tag gcr.io/$PROJECT_ID/cloud-run-sql-demo



Deploy to Cloud Run:

gcloud run deploy cloud-run-sql-demo \
  --image gcr.io/$PROJECT_ID/cloud-run-sql-demo \
  --add-cloudsql-instances $PROJECT_ID:us-central1:cloudsql-demo \
  --set-env-vars INSTANCE_CONNECTION_NAME=$PROJECT_ID:us-central1:cloudsql-demo,DB_USER=$DB_USER,DB_PASS=$DB_PASS,DB_NAME=$DB_NAME \
  --region us-central1 \
  --platform managed \
  --allow-unauthenticated



Access the service:

https://cloud-run-sql-demo-<PROJECT_NUMBER>.us-central1.run.app




Requirements

Google Cloud Project with billing enabled.

Cloud SQL PostgreSQL instance created and accessible.

Cloud Run enabled.

IAM permissions to deploy services and connect to SQL.

Next Steps

Add authentication for protected routes.

Add migrations and schema management.

Extend application logic with more tables and queries.



Author
Festus Okagbare – Cloud/DevOps Enthusiast