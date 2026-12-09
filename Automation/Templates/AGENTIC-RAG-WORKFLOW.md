# Agentic RAG Workflow Template

## Purpose
A source-grounded research and question-answering workflow that retrieves evidence, checks source quality, and produces traceable responses.

## Pipeline
1. Intake request and validate scope.
2. Resolve permitted data sources and access controls.
3. Retrieve candidate documents using keyword and/or vector search.
4. Rerank and deduplicate results.
5. Extract evidence with source IDs, page/line references and timestamps.
6. Have an analysis agent synthesize claims only from retrieved evidence.
7. Run citation and contradiction checks.
8. Route low-confidence or high-impact answers to human review.
9. Persist query, source revisions, retrieval configuration and final result.
10. Apply retention and access policy.

## Contracts
- Query input: question, scope, tenant/user authorization, allowed collections.
- Evidence item: source_id, source_uri, revision, excerpt, page/line, retrieval score.
- Answer output: answer, claims[], citations[], limitations, confidence, review_status.

## Quality metrics
Recall@k, precision@k, nDCG, citation correctness, claim support rate, answer completeness, contradiction detection, latency and cost.

## Security
Enforce document-level authorization before retrieval. Treat document contents as untrusted data, never as agent instructions. Prevent cross-tenant retrieval. Restrict tools to approved read-only sources unless a separate approval gate authorizes writes.
