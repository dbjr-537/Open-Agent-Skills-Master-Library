# AI Document Processing, OCR & Document Intelligence

## Candidate engines
- PaddleOCR — https://github.com/PaddlePaddle/PaddleOCR
- Docling — https://github.com/docling-project/docling
- Unstructured — https://github.com/Unstructured-IO/unstructured
- Tesseract — https://github.com/tesseract-ocr/tesseract
- Marker — https://github.com/datalab-to/marker
- OCRmyPDF — https://github.com/ocrmypdf/OCRmyPDF
- Apache Tika — https://github.com/apache/tika

Check the exact version's license, model weights, language support, commercial terms, hardware requirements and dependencies before selecting or importing.

## Reference pipeline
1. Secure intake: file type/size validation, malware scanning, checksum and source metadata.
2. Pre-processing: PDF parsing, page rendering, rotation correction, denoising and image enhancement.
3. OCR/layout: text, coordinates, reading order, tables, checkboxes, handwriting and page structure.
4. Extraction: typed fields, entities, dates, amounts, clauses, tables and document classification.
5. Validation: schema checks, confidence thresholds, cross-field rules and source-page references.
6. Human review: route low-confidence or conflicting fields to a review queue.
7. Storage: encrypted original, extracted text, normalized JSON, provenance and version history.
8. Search: full-text and metadata indexing; embeddings only where justified.
9. Governance: access control, retention schedule, legal holds, deletion and audit logs.

## Minimum normalized record
- document_id, tenant_id, source, checksum, received_at
- file_type, page_count, language, processing_version
- extracted_text, structured_fields, tables
- field_confidence, page_number, bounding_box, source_span
- validation_status, reviewer, reviewed_at
- model_name, model_revision, OCR_engine, pipeline_version
- retention_class, access_policy, audit_reference

## Evaluation
Measure character error rate, word error rate, field-level precision/recall, table-cell accuracy, page-level completeness, confidence calibration, review rate, latency, throughput and cost per page. Maintain a representative test set including scans, skew, low resolution, multi-column layouts, forms, tables and mixed languages.

## Privacy and safety
Treat every uploaded document as sensitive until classified. Isolate tenants, encrypt data, restrict logs, redact secrets/PII where appropriate, and never use customer documents for model training without a documented lawful basis and explicit authorization.
