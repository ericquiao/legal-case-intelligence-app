## Discussion Summary
- Problem: A Philippine law office needs one system that can accept unsorted legal files, organize them into matters, surface case context, and reduce the risk of missed hearings, deadlines, and service follow-up.
- Users: The first build should prioritize a small office workflow for an Admin / Owner-Lawyer and a Secretary.
- Main flow: Upload a legal document, run mocked OCR/extraction, detect the case title, suggest the matter, confirm a detected hearing, and view the updated matter dashboard.
- Constraints: The requested product is much broader than a 1-2 hour localhost build, so the first version must focus on one operational slice and defer advanced automation, billing depth, live courier tracking, and full procedural intelligence.
- Proposed stack: Default rapid-ai-builder stack of Angular, FastAPI, SQLite, and Tailwind CSS.

## Scope Decisions
- First-build flow confirmed: Upload document -> OCR mock -> detect case title -> suggest matter -> confirm hearing -> show matter dashboard.
- Stack confirmed: Angular + FastAPI + SQLite + Tailwind CSS.
- AI/OCR confirmed for v1: Mock AI extraction and mock/basic OCR behavior only. Real OCR and LLM-backed extraction move to iteration 2.
- Mandatory v1 modules confirmed: Document upload, basic OCR mock, matter creation, hearing detection, and matter dashboard.
- Deployment scope confirmed: Single-office only for version one.

## Scope Lock
- Features included:
  - Simple role-aware local experience for two user types: Admin / Owner-Lawyer and Secretary.
  - Matter list and matter detail pages with core fields: case title, docket number, case type, court/agency, branch, client, opposing party, status, current stage, notes.
  - Upload inbox for legal documents with local file metadata capture.
  - Mock OCR/extraction pipeline that returns suggested document type, extracted text summary, case title, docket number, party names, and hearing date when sample content supports it.
  - User confirmation flow to link an uploaded file to an existing matter or create a new matter.
  - Hearing confirmation screen that lets the user confirm or edit extracted hearing data before saving.
  - Matter dashboard showing current stage, recent uploads, linked hearings, and matter details after confirmation.
  - Basic search/filtering across matters and uploaded documents using stored metadata.
  - Seed/sample data representing Philippine legal matters and document types.
- Features excluded:
  - Real OCR engine integration.
  - Real LLM integration for extraction/classification.
  - Google OAuth and live Google Calendar sync.
  - Email forwarding/upload integration.
  - Live PhilPost or LBC tracking integrations.
  - Deadline tracking as a primary v1 workflow beyond simple extracted metadata display.
  - Full correspondence drafting, proof-of-service generation, and registry workflows.
  - Full client management and billing ledgers.
  - Full stage engine coverage for all case categories and automated next-task logic.
  - Multi-tenant support.
  - Cloud storage and production-grade deployment concerns.
- Assumptions:
  - The first build is for a single law office on localhost.
  - The default framework stack is locked for the first build.
  - AI and OCR behavior will be mocked or implemented with deterministic sample extraction rather than external services.
  - Authentication can be simplified for the first local version, with role simulation preferred over full auth.
  - Calendar sync, courier tracking, billing, and advanced stage automation are later-phase concerns.
- Mocked integrations:
  - AI document classification and extraction.
  - OCR text extraction.
  - Hearing detection.
  - Google Calendar event creation preview.
- Acceptance criteria:
  - A user can open the app locally and view a matter list populated with sample legal matters.
  - A user can upload a sample document and receive mocked OCR/extracted fields including a suggested case title.
  - A user can link the uploaded document to an existing matter or create a new matter from the suggestion flow.
  - A user can confirm or edit at least one detected hearing and save it to the matter.
  - A user can open a matter detail page and see the current stage, recent uploads, hearing details, and linked matter information.
  - A user can search or filter matters/documents using basic stored metadata.

## Recommended First-Build Decision
- Freeze the first localhost milestone around one end-to-end workflow: upload document -> OCR mock -> detect case title -> suggest matter -> confirm hearing -> view updated matter dashboard.
- Defer correspondence, billing, live integrations, deadline-heavy workflow expansion, and full procedural intelligence until after the first local workflow works cleanly.
