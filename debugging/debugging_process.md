# Debugging Process

## Problem Statement

The multi-agent pipeline showed three intermittent issues:

1. Timeout while retrieving documents.
2. Malformed JSON returned by the writer agent.
3. Successful execution with incorrect data.


## Step 1 – Reproduce the Issue

I executed the pipeline multiple times to reproduce each failure scenario.

Observed:

- Timeout errors
- Invalid JSON responses
- Successful executions



## Step 2 – Isolate the Failing Component

Each agent prints its execution status.

This helped identify whether the Planner, Retriever, or Writer agent was responsible.


## Step 3 – Investigate Timeouts

The Retriever agent intermittently timed out.

Solution:

- Added retry logic (3 attempts)
- Surface a clear error after retries fail


## Step 4 – Validate Output

Malformed JSON caused downstream failures.

Solution:

- Added JSON validation using `json.loads()`
- Reject invalid responses immediately


## Step 5 – Correct Wrong Responses

Incorrect outputs can silently pass through the pipeline.

Solution:

- Added output validation
- Restricted the writer to produce structured, deterministic responses
- In production, this could be extended with schema validation or human review for critical workflows



## Final Improvements

- Retry mechanism
- JSON validation
- Clear error handling
- Deterministic structured output

These changes make the pipeline more reliable and easier to debug.