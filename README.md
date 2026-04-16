# Aviara Labs – AI Automation Engineer Assignment

This repository contains the production-grade implementation of the AI-Powered Lead Automation System.

## 🚀 Architecture Overview
The system follows a microservices-inspired architecture:
1. **n8n (Workflow Engine):** Handles incoming webhooks, orchestrates API calls, and aggregates data.
2. **FastAPI (Backend):** Provides stateless, high-performance endpoints for data enrichment and intent classification.

### Workflow Execution Flow
1. **Webhook Receiver:** Captures incoming lead payload.
2. **Enrichment Node:** Sends a POST request to `/enrich` to fetch company size, industry, and LinkedIn URL.
3. **Classification Node:** Sends a POST request to `/classify` to determine user intent based on their message.
4. **Aggregation:** Combines raw lead data with enriched properties and AI intent into a structured JSON payload.

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.9+
- Node.js (for running n8n locally)

### 1. Backend Setup (FastAPI)
Navigate to the backend directory and install dependencies:
```bash
pip install -r requirements.txt
# OR manually: pip install fastapi uvicorn "pydantic[email]"