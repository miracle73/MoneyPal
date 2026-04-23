# MoneyPal

Multi-agent AI financial advisor for young Nigerians/Africans. Built with FastAPI + React, deployed to AWS.

## Architecture

```
            ┌──────────────────────────────────────┐
            │        CloudFront + S3               │
            │  Vite React SPA (Landing/Chat/etc.)  │
            └──────────────┬───────────────────────┘
                           │  HTTPS
                           ▼
            ┌──────────────────────────────────────┐
            │      App Runner (FastAPI)            │
            │                                      │
            │  ┌─ Profiler ──┐  ┌─ Diagnostic ─┐  │
            │  │ collects    │  │ DTI, EF mo,  │  │
            │  │ profile     │─►│ savings rate │  │
            │  └─────────────┘  └──────┬───────┘  │
            │                           ▼          │
            │  ┌─ Action ────┐  ┌─ Advisor ────┐  │
            │  │ 30-day plan │◄─│ NG-context   │  │
            │  └─────┬───────┘  └──────────────┘  │
            └────────┼─────────┬───────┬──────────┘
                     │         │       │
                     ▼         ▼       ▼
                  Aurora     SQS    Secrets
                  (PG)     (bus)    Manager
                                   │
                                   ▼
                             OpenRouter API
                            (Claude 3.5 Sonnet)
```

## Local setup

### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add OPENROUTER_API_KEY
uvicorn main:app --reload
# -> http://localhost:8000/docs
```

### Frontend
```bash
cd frontend
npm install
cp .env.example .env   # VITE_API_URL=http://localhost:8000
npm run dev
# -> http://localhost:5173
```

## AWS deployment order

1. **Terraform** — provisions all infrastructure
   ```bash
   cd terraform
   cp terraform.tfvars.example terraform.tfvars   # fill in secrets
   terraform init
   terraform fmt && terraform validate
   terraform apply
   ```
2. **Push first Docker image** — App Runner needs an image to start
   ```bash
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <acct>.dkr.ecr.us-east-1.amazonaws.com
   docker build -t moneypal-backend ./backend
   docker tag moneypal-backend:latest <acct>.dkr.ecr.us-east-1.amazonaws.com/moneypal-backend:latest
   docker push <acct>.dkr.ecr.us-east-1.amazonaws.com/moneypal-backend:latest
   ```
3. **Initialize DB schema** — open AWS RDS Query Editor, connect to the Aurora cluster (database `moneypal`), and run `backend/db/schema.sql`.
4. **Build + sync frontend** to S3 and invalidate CloudFront (the GitHub workflow does this automatically on push to `main`).
5. **Update CORS** — set `frontend_origin` in `terraform.tfvars` to the CloudFront URL and `terraform apply` again.

## GitHub Actions secrets

| Secret | Example |
|---|---|
| `AWS_ACCESS_KEY_ID` | AKIA… |
| `AWS_SECRET_ACCESS_KEY` | … |
| `AWS_REGION` | `us-east-1` |
| `APP_RUNNER_SERVICE_ARN` | from `terraform output app_runner_service_arn` |
| `S3_BUCKET_NAME` | from `terraform output frontend_bucket_name` |
| `CLOUDFRONT_DISTRIBUTION_ID` | from `terraform output cloudfront_distribution_id` |
| `VITE_API_URL` | `https://<apprunner-host>` |

## AWS resources created

- **ECR** — `moneypal-backend` repo
- **App Runner** — `moneypal-backend` service (1 vCPU / 2 GB)
- **S3** — `moneypal-frontend-<rand>` bucket (private)
- **CloudFront** — distribution fronting the bucket
- **Aurora Serverless v2 (PostgreSQL 15)** — cluster `moneypal-aurora`, min 0.5 ACU
- **SQS** — `moneypal-agent-bus` standard queue
- **Secrets Manager** — `moneypal/openrouter-api-key`, `moneypal/db-credentials`
- **CloudWatch** — `/aws/apprunner/moneypal-backend` log group
- **IAM** — App Runner ECR access role + task role (Secrets, SQS, Bedrock, Logs)

## Agents

| Agent | Job |
|---|---|
| Profiler | Conversational data collection (income, expenses, debts, goals) |
| Diagnostic | Computes debt-to-income, emergency fund months, savings rate |
| Advisor | Naija-context advice (inflation, japa, black tax, ajo/esusu) |
| Action | Outputs 30-day plan as structured JSON |

The orchestrator in `backend/main.py` runs them sequentially the moment the Profiler emits a `PROFILE_READY` block. Inter-agent messages publish to SQS (in-memory fallback if `SQS_QUEUE_URL` is unset).

## Switching to Bedrock

Set `USE_BEDROCK=true` in App Runner env vars. The task role already has `bedrock:InvokeModel`.
