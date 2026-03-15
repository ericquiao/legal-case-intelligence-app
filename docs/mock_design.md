Mock Design

Phase: MOCK

Purpose:
The MOCK phase simulates the intended law office workflow while keeping behavior deterministic, fast, and easy to validate locally.

Simulated System Behavior:
The user uploads a legal document through the interface. Instead of invoking a real OCR engine, the backend returns predictable extracted text and structured case data. The system then simulates matter matching and hearing detection using mocked logic that produces repeatable results for the same inputs.

Workflow Coverage:
The mock design validates the main product journey: upload document, review extracted data, associate information with a matter, confirm a detected hearing, and view the resulting matter dashboard. This provides a usable demonstration of the core user experience without depending on external AI or OCR services.

Design Intent:
This phase is meant to validate workflow clarity, UI expectations, data handoff between frontend and backend, and basic persistence behavior. It is not intended to measure real OCR accuracy or production extraction quality. Those concerns are deferred to later phases once the user flow and data model are stable.
