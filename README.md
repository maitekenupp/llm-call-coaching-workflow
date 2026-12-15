# LLM-Powered Coaching for Healthcare Sales

A portfolio case study in turning an inconsistent, manual review process into evidence-based coaching. The demo uses a fictional inquiry about home support services, an independently written rubric, and a simulated model response.

## The problem I wanted to solve

A coach needs to know which behavior to reinforce and what the rep should try next. A transcript is useful evidence, but reading an entire call to find those moments takes time. I wanted a review record that a coach could scan, verify against the call, and use in their next conversation with the rep.

## Why scoring is subjective

Two coaches can hear the same call and disagree. One might count an offer to send information as a clear next step. Another might give partial credit because nobody agreed on who would follow up or when. An opening can sound warm without including a greeting or an introduction. In a healthcare inquiry, a terse exchange can also reflect what the caller is comfortable sharing. Missing information shouldn't automatically become a negative judgment about the rep or caller.

I addressed this by defining what each score looks like in observable language and requiring transcript evidence. For example, next steps earns 0 when no action is discussed, 2 when the rep offers a vague follow-up, and 5 when both sides agree on an action, owner, and timing. Those anchors give reviewers a concrete basis for discussing a disagreement.

## How I designed the workflow

**Classify the call before scoring it.** A recording can contain a new service inquiry, a scheduling question from an existing customer, or an unrelated call. The workflow checks the call type first. The local demo returns no coaching record for a non-sales call.

**Make the rubric observable.** I turned broad ideas like “good opening” and “clear follow-up” into things a reviewer can hear. Did the rep greet the caller? Did they ask what prompted the call? Did they agree on a next action and timing? In the example, discovery scores well, the greeting is absent, and the next step gets partial credit because the rep promises a link without agreeing on a date.

**Let the model interpret language and let code calculate the score.** The model identifies behaviors, cites a short transcript excerpt, and suggests a coaching action. The validator checks that each positive score has an excerpt present in the transcript. Code then applies the weights and bonus checks. The same structured response produces the same total on each run.

**Give the coach a record they can inspect.** The output includes the score, criterion-level evidence, and one coaching suggestion. The example enters a review queue. A quote can be real and still support the wrong score, so a coach remains responsible for interpreting the evidence.

## The rubric in this demo

| Criterion | What the reviewer looks for | Max |
| --- | --- | ---: |
| Greeting | Opens the conversation with an appropriate greeting | 5 |
| Discovery | Asks what prompted the call and elicits the caller's goal | 5 |
| Clarification | Asks follow-up questions that make the need specific | 5 |
| Solution fit | Connects a proposed solution to an expressed need | 5 |
| Next steps | Defines an action, who owns it, and when it will happen | 10 |
| Closing | Ends clearly and gives the caller a chance to ask questions | 5 |
| Evidence-backed bonuses | Up to five specific observations, each worth one point | 5 |
| **Total** | | **40** |

Each category uses a raw 0–5 score. Zero means the behavior is absent, intermediate scores represent partial execution, and five means the behavior is clearly demonstrated. Next steps counts twice because the call should leave both people clear on what happens next.

## What a coach sees

![Fictional coaching review with a score of 21 out of 40, criterion scores, transcript excerpts, and a coaching recommendation](docs/coaching-report.png)

## Scope and data handling

This is coaching for a commercial inquiry about services. The example contains no real recordings, caller identities, or health details. A coach reviews the score before using it as feedback. Where the transcript is incomplete or ambiguous, the review should record that uncertainty.

## Run the local demo

Run `python demo.py` from this directory. It reads `sample.json`, validates the simulated model response, and prints a CRM-ready JSON record. No credentials or external services are required.

In an integrated implementation, n8n would receive the Zoom Phone transcript, route the eligible call to Gemini on Vertex AI, validate the structured response, and send the record to Zoho CRM for review. Use the source call ID to make CRM retries safe. Route malformed or ambiguous results to manual review.

To evaluate the workflow, I would compare model and coach scores criterion by criterion on a reviewed sample. I would look closely at disagreements involving missing evidence, vague next steps, and calls that were hard to classify. I would have two coaches score the same sample independently, compare their agreement with model-to-coach agreement, and revise ambiguous score anchors before expanding the pilot.
