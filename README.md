# AI Systems Assignment

## Overview

This project demonstrates three core software engineering skills commonly required for AI systems:

- Token and cost optimization for LLM pipelines
- Debugging unreliable multi-agent workflows
- CI/CD automation using GitHub Actions

---

# Project Structure

```
ai-systems-assignment
│
├── token-optimization
│   ├── before.py
│   ├── optimized.py
│   ├── sample_query.txt
│   └── results.md
│
├── debugging
│   ├── broken_pipeline.py
│   ├── fixed_pipeline.py
│   └── debugging_process.md
│
├── deployment
│   ├── app.py
│   ├── test_app.py
│   └── requirements.txt
│
└── .github
    └── workflows
        └── ci.yml
```

---

# Part 1 – Token Optimization

## Problem

The initial pipeline passed:

- Entire conversation history
- Entire documentation
- Repeated system prompts

to every downstream agent.

This resulted in approximately **8205 input tokens**.

## Optimizations

### 1. Context Compression

Instead of forwarding the complete conversation history, only a concise summary is sent.

Benefits:

- Lower token usage
- Faster inference
- Reduced API cost

---

### 2. Retrieval Filtering

Instead of sending all documentation, only the relevant document snippets are included.

Benefits:

- Removes irrelevant context
- Improves retrieval quality
- Reduces prompt size

---

## Results

| Metric | Before | After |
|---------|---------|--------|
| Estimated Tokens | 8205 | 39 |
| Characters | 57242 | 283 |
| Token Reduction | 99.52% |

> Note: This implementation is a simplified simulation. In production systems, similar techniques generally achieve 60–80% token reduction while maintaining output quality.

---

# Part 2 – Debugging

The simulated multi-agent pipeline intentionally reproduced three intermittent issues:

- Timeout during retrieval
- Malformed JSON responses
- Successful execution with incorrect data

## Debugging Process

1. Reproduced each issue by executing the pipeline multiple times.
2. Added logging to identify the failing component.
3. Added retry logic for timeout failures.
4. Added JSON validation before downstream processing.
5. Returned deterministic structured responses to avoid incorrect outputs.

---

# Part 3 – CI/CD

Implemented a basic GitHub Actions workflow.

Pipeline:

- Checkout repository
- Install dependencies
- Run automated tests
- Deploy to staging on merge to main

---

## Secrets

Sensitive values should be stored using GitHub Actions Secrets.

Examples:

- OPENAI_API_KEY
- DATABASE_URL
- AWS_ACCESS_KEY_ID
- AWS_SECRET_ACCESS_KEY
- VERCEL_TOKEN

---

## Rollback Strategy

If deployment fails:

1. Stop further deployments.
2. Roll back to the previous stable release.
3. Verify application health using the `/health` endpoint.
4. Investigate logs.
5. Fix, test, and redeploy.

---

# Running the Project

## Token Optimization

```
cd token-optimization
python before.py
python optimized.py
```

## Debugging

```
cd debugging
python broken_pipeline.py
python fixed_pipeline.py
```

## Deployment

```
cd deployment
python app.py
```

Run tests:

```
python -m pytest
```

---

# Technologies Used

- Python 3.12
- Flask
- Pytest
- GitHub Actions

---

# Author

Ssruvi Rupani