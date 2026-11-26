# BankText — Financial Document Classification System

A proposed text-classification workflow for routing banking and financial documents to the appropriate processing queue. It is intended for document-operations teams handling mixed collections whose filenames or submission channels do not reliably identify the document type.

The main scenario is to classify the extracted text of a complete document, return a supported category with a model score, and send uncertain or unsuitable inputs to manual review.

**Status: Concept — implementation is not included in this repository.** No classifier, labeled document collection, OCR integration, or measured classification results are provided.

## Proposed Workflow

1. Define a document taxonomy with inclusion rules and examples. Decide how to handle mixed-content files, unsupported categories, and documents that require additional context.
2. Supply extracted text, document IDs, source metadata, and reviewed labels. Preserve page boundaries where useful, while keeping the complete document as the classification unit.
3. Separate development and evaluation documents by relevant source, customer, or time boundaries. Keep duplicate files and closely related templates from leaking across partitions.
4. Fit a sparse text baseline and compare a more complex representation only if the baseline's errors justify it. Select routing thresholds using development data and operational review requirements.
5. Return a predicted category, score, model version, and routing decision. Retain insufficient-text and unsupported-input flags separately from the category prediction.

## Proposed Design

A compact pipeline would connect text preparation, feature extraction, classification, and routing. An initial TF-IDF representation with a linear classifier would provide a transparent baseline before considering a document encoder.

The proposed evaluation would report macro F1, per-category precision and recall, confusion counts, and coverage at the selected review threshold. Routing coverage would be considered alongside error rates: sending fewer documents to review would not be an improvement if incorrect automatic routing increases beyond the accepted limit. Model scores would require calibration assessment before being interpreted as probabilities.

## Illustrative Example

A supplied taxonomy might include account statements, payment orders, and loan agreements. A document containing repeated transaction entries and opening and closing balances could be routed as a candidate account statement. Empty extracted text would instead produce an insufficient-text flag and a review decision.

These are hypothetical routing examples, not outputs from an implemented model.

## Scope & Limitations

The concept begins with supplied text; scanning and OCR are outside the initial scope. Extraction errors, unseen templates, and terminology changes may affect classification. Confidential identifiers would require appropriate handling in any implementation. Document categorization would not establish authenticity, extract verified transaction values, or perform compliance decisions.
