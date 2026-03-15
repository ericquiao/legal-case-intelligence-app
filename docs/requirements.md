## Idea Snapshot
- Application: A web-based law office operating system for Philippine legal practice that combines matter management, AI-powered document intelligence, hearing/deadline tracking, correspondence tracking, client management, and billing in one searchable workspace.
- Core idea: Let a law office upload legal files as-is without manual sorting, automatically extract and organize matter data, track procedural progress, and manage operational follow-through such as hearings, deadlines, service of letters, and billing.
- Expected outcome: Reduce administrative overhead, prevent missed hearings/deadlines, improve document retrieval, and give lawyers and staff a reliable matter-by-matter operational dashboard.

## Requirements Summary
- Problem: Philippine law offices often manage case files, procedural updates, hearings, deadlines, outgoing letters, courier receipts, and billing across fragmented folders, email threads, paper records, and manual trackers. This creates heavy administrative work, weak searchability, and risk of missed procedural events or incomplete service records.
- Users: Primary users are owner-lawyers/admins and secretaries in Philippine legal practices handling criminal, civil, labor, DAR/agrarian, HSAC/real estate, special proceedings, LCR judicial petitions, and administrative or quasi-judicial matters.
- Primary user journey: A staff member uploads any legal file without renaming it, the system runs OCR and AI extraction, suggests or creates the correct matter, updates the matter timeline/stage, surfaces hearings and deadlines for confirmation, syncs confirmed hearings to Google Calendar, and stores related correspondence, delivery status, and billing data in the same matter workspace.
- Goals:
  - Centralize matter, document, hearing, deadline, correspondence, client, and billing records in one web app.
  - Eliminate manual file naming and rigid folder organization during upload.
  - Provide natural-language and filtered search across documents, matters, and correspondence.
  - Detect and track procedural stages for Philippine legal matters.
  - Extract hearing and deadline data from uploaded documents and support Google Calendar sync.
  - Track outgoing letters and courier/service status with a searchable registry book.
  - Maintain matter dashboards with current stage, next step, key dates, recent uploads, and operational status.
  - Maintain client and billing records linked to matters.
- Constraints:
  - Must be tailored to Philippine legal practice and terminology.
  - Must support at least two permissioned roles: Admin / Owner-Lawyer and Secretary.
  - Must handle mixed-format uploads including PDFs, Word files, scans, photos, screenshots, notices, pleadings, contracts, receipts, and courier proofs.
  - Must support OCR for scanned or image-based uploads.
  - Must preserve a review/confirmation step for AI-detected hearings, deadlines, and procedural stage changes.
  - Must integrate with Google OAuth and Google Calendar at minimum.
  - Optional/future integrations such as PhilPost/LBC live tracking, Gmail/Outlook, Drive/OneDrive, and SMS reminders should not be assumed as part of the first scoped build.
- Non-goals:
  - Full architecture design or implementation details at this stage.
  - Finalized automation for every court- or agency-specific workflow in the first pass.
  - Guaranteed live courier API integrations in the first version.
  - Full eCourt folder structure integration in the initial step.
- Success criteria for localhost:
  - A user can create and access matters, clients, and core dashboards.
  - A user can upload supported legal files and see extracted metadata suggestions.
  - A user can search documents and matters using natural-language-like queries and structured filters.
  - A user can confirm detected hearings and deadlines and see them linked to a matter.
  - A user can record outgoing correspondence with service details and searchable delivery status.
  - A user can view matter dashboards showing current stage, recent activity, and upcoming dates.

## Main Users
- Admin / Owner-Lawyer who oversees matters, strategy notes, hearings, deadlines, correspondence, and billing.
- Secretary who uploads files, confirms extracted data, manages scheduling support, records outgoing correspondence, and maintains operational records.

## Main Problem
- The system solves the law office’s need for a single operational workspace that can ingest unstructured legal files, understand which matter they belong to, surface case progress and next actions, and track critical operational follow-through such as hearings, deadlines, and proof of service.

## Key Features
- Role-based authentication for Admin / Owner-Lawyer and Secretary.
- Matter/case management with status, stage, linked records, notes, and dashboard view.
- AI-assisted upload pipeline with OCR, document classification, metadata extraction, matter matching, and matter creation suggestion.
- AI extraction of case, party, property, hearing, deadline, and tracking fields.
- Natural-language and filtered search across legal documents and matter records.
- Procedural stage engine for criminal, civil, special proceedings, and LCR judicial petition workflows, with stage suggestions and history.
- Hearing extraction, confirmation flow, and Google Calendar synchronization with duplicate avoidance and reminders.
- Deadline tracking with reminders, color-coded urgency, and optional calendar sync.
- Correspondence and courier tracking for letters, service mode, tracking numbers, status monitoring, and searchable registry.
- Proof-of-service support including affidavit draft support and annex/proof record linkage.
- Litigation dashboard per matter with stage, timeline, key dates, uploads, correspondence, billing summary, and notes.
- Client management and billing with client vault, fee tracking, expenses, balances, and printable statements.

## Initial Functional Requirements
- The system must allow users to upload legal documents in mixed formats without requiring manual renaming or manual pre-sorting.
- The system must run OCR on scanned/image-based files and store extracted text for downstream search and AI extraction.
- The system must classify uploaded documents into legal and operational document types such as pleadings, notices, affidavits, orders, contracts, titles, emails, screenshots, and courier receipts.
- The system must extract key fields when available, including case title, docket number, court/agency, branch, parties, dates, hearing details, stage indicators, property details, and tracking numbers.
- The system must suggest the most likely matter for each uploaded file and support creating a new matter when no reliable match exists.
- The system must maintain matter records with linked documents, hearings, deadlines, correspondence, billing records, stage history, and matter status.
- The system must support procedural stage tracking and suggestion flows for the specified Philippine case categories.
- The system must detect likely hearing dates and deadlines from uploaded documents and require user confirmation before saving.
- The system must support Google sign-in/OAuth and Google Calendar event creation/update for hearings, with reminders and duplicate avoidance.
- The system must maintain a deadline tracker for litigation and compliance timelines and show overdue/upcoming items clearly.
- The system must support drafting/storage of outgoing letters and recording service mode, recipient, address, responsible lawyer, and supporting receipts.
- The system must maintain service tracking records for PhilPost registered mail, LBC, and other delivery modes, including delivery status and follow-up reminders.
- The system must provide a searchable correspondence registry and searchable document repository.
- The system must provide dashboards and detail pages for matters, hearings, deadlines, correspondence, clients, billing, and integrations.

## Missing Information For /discuss
- What is the most important first-build flow for a 1-2 hour local prototype: upload-and-auto-organize, hearing/deadline extraction, correspondence tracking, or matter dashboarding?
- Should the first build use the framework’s default stack, or do you already want a specific stack for frontend, backend, database, auth, and storage?
- Is this intended for a single law office only, or should the product eventually support multiple firms/tenants?
- How many users and matters should the first version realistically support?
- Which module is mandatory for version one versus acceptable as later-phase scope: billing, client management, correspondence tracking, calendar sync, or advanced stage engine logic?
- What level of AI behavior is expected in the first build: mock/demo extraction, rules plus OCR, or real LLM-powered extraction?
- What document upload volume and file size should the first version assume?
- Are there any legal/privacy/security requirements that must shape the first scope, such as audit logs, encryption expectations, document retention, or client confidentiality controls?
- Should email upload/forwarding be part of the first build or deferred?
- Should courier tracking in the first build be manual status entry only, or should we plan for live PhilPost/LBC status fetching?
- What billing workflows matter most initially: fee ledger only, printable statements, appearance fee tracking, expenses, or receivables aging?
- Are there existing matter naming conventions, stage conventions, or document taxonomies the system should follow?
