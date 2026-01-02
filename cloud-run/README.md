# Cloud Run Deployment

This folder explains how the **same container** is deployed to Cloud Run.

## Deploy

```bash
gcloud run deploy hello-cloud-run   --source .   --region us-central1   --allow-unauthenticated   --set-env-vars PLATFORM=cloud-run
```

## What Cloud Run Manages

- Servers and nodes
- Autoscaling
- HTTPS and load balancing

## What You Manage

- Docker image
- Environment variables
- HTTP endpoints
