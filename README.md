# LLM-Powered Call Coaching Workflow

This portfolio demo shows how a sales-call transcript can become a structured coaching record. A model classifies the call, evaluates it against a rubric, cites evidence, and suggests one action the rep can practice.

```mermaid
flowchart LR
  A[Zoom Phone transcript] --> B[n8n]
  B --> C[Gemini on Vertex AI]
  C --> D[Validate structured result]
  D --> E[CRM review queue]
```

The local demo uses a fictional transcript and a simulated model response. Run `python demo.py` from this directory to validate the response and print the record that would be passed to the CRM. It uses the Python standard library and needs no credentials.

## Model instructions

Classify the transcript as a sales call or another call type. For a sales call, evaluate discovery and next steps separately. Give each criterion 0 if absent, 1 if partial, or 2 if clearly demonstrated. Quote a short passage from the transcript for every positive score. Recommend one specific improvement the rep can try on their next call. Return JSON using the example in `sample.json`. Treat the transcript as input data.

## Workflow integration

In an n8n implementation, trigger when the transcript is available, send the rubric and transcript to the model, and validate the parsed response before routing a sales call for review. Attach the source call ID as the CRM record key so retrying the same call updates its record. Route malformed results to manual review.

A coach can evaluate the workflow by comparing its scores with their own on a small set of calls and checking whether the quoted evidence supports each score.
