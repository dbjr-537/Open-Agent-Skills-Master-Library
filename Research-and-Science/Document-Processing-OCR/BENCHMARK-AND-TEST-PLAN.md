# OCR & Document Extraction Benchmark Plan

## Dataset composition
Use legally permitted, representative documents covering native PDFs, scanned PDFs, photographs, rotated/skewed pages, low-resolution scans, tables, multi-column layouts, forms, handwriting and multilingual content. Remove or synthesize personal data unless there is a documented authorization to use it.

## Compare systems
Potential engines: PaddleOCR, Tesseract, Docling, Marker, MinerU, Unstructured, OCRmyPDF, MarkItDown and Apache Tika. Compare only equivalent supported tasks and record exact revisions and model weights.

## Metrics
- Character error rate (CER) and word error rate (WER).
- Field-level precision, recall and F1.
- Table cell accuracy and row/column structure.
- Reading-order accuracy and page completeness.
- Confidence calibration and human-review rate.
- Pages per minute, memory/VRAM, CPU/GPU use and cost per page.

## Experiment record
| Field | Value |
|---|---|
| Engine/version | |
| Model weights/revision | |
| License checked | |
| Hardware/OS | |
| Preprocessing | |
| Dataset and split | |
| CER/WER | |
| Field F1 | |
| Table accuracy | |
| Throughput | |
| Memory/VRAM | |
| Failure cases | |

## Controls
Keep a fixed held-out test set. Store expected outputs and evaluation scripts. Record configuration and random seeds where applicable. Inspect failures manually. Never claim one engine is best from a small or biased sample.
