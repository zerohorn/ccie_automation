# Link library addendum — Verified 2026-10-27 (unit 18, 2.1)
(Merge into daily-notes/link-library.md; saved separately.)

TIP: unrestricted WebSearch returned spam/blog results for FastAPI/Flask; use allowed_domains (fastapi.tiangolo.com, flask.palletsprojects.com, spec.openapis.org). All URLs below came verbatim from this run's domain-restricted searches except RFC 9110 (constructed RFC). All fetched OK, no cross-host redirects.

- https://fastapi.tiangolo.com/tutorial/first-steps/ | "First Steps - FastAPI" | 2.1 | current | ✅ | 2026-10-27 | search. fastapi dev, /docs /redoc /openapi.json, path operation terms, return types.
- https://fastapi.tiangolo.com/tutorial/body/ | "Request Body - FastAPI" | 2.1 | current | ✅ | 2026-10-27 | search. BaseModel POST/PUT, path/query/body rules, model_dump (Pydantic v2). No status code for invalid body.
- https://fastapi.tiangolo.com/tutorial/handling-errors/ | "Handling Errors - FastAPI" | 2.1 | current | ✅ | 2026-10-27 | search. HTTPException, headers, exception_handler, RequestValidationError override; default body sample uses old type_error.integer.
- https://fastapi.tiangolo.com/tutorial/response-model/ | "Response Model - Return Type - FastAPI" | 2.1 | current | ✅ | 2026-10-27 | search. response_model priority, UserIn/UserOut, exclude_unset.
- https://fastapi.tiangolo.com/tutorial/response-status-code/ | "Response Status Code - FastAPI" | 2.1,2.3 | current | ✅ | 2026-10-27 | harvested from search-listed tutorial pattern/related (PROVENANCE DEVIATION: URL linked from response-model page nav, fetched OK). status_code on decorator, 201/204, fastapi.status.
- https://fastapi.tiangolo.com/tutorial/testing/ | "Testing - FastAPI" | 2.1 | current | ✅ | 2026-10-27 | search. TestClient, httpx, pytest.
- https://flask.palletsprojects.com/en/stable/quickstart/ | "Quickstart — Flask Documentation (3.1.x)" | 2.1 | Flask 3.1.x | ✅ | 2026-10-27 | search. Routes, methods, dict/list JSON, abort, errorhandler, tuples. No request.get_json.
- https://spec.openapis.org/oas/v3.1.1.html | "OpenAPI Specification v3.1.1" | 2.1 | OAS 3.1.1 | ✅ | 2026-10-27 | search. OpenAPI Object fields s4.8.1.1; Operation s4.8.10.1; last ~31K unread.
- https://www.rfc-editor.org/rfc/rfc9110 | "RFC 9110: HTTP Semantics" | 2.1,2.3,5.5 | RFC | ✅ | 2026-10-27 | constructed RFC. Read to s7.6 only (118K chars).
- Search-result URLs seen, NOT fetched: https://fastapi.tiangolo.com/ ; /tutorial/ ; /tutorial/bigger-applications/ ; /tutorial/dependencies/ ; /tutorial/body-fields/ ; /tutorial/body-updates/ ; /tutorial/security/simple-oauth2/ ; /reference/exceptions/ ; /advanced/path-operation-advanced-configuration/ ; https://flask.palletsprojects.com/en/stable/api/ ; .../patterns/appfactories/ ; .../tutorial/ ; https://spec.openapis.org/oas/v3.2.1.html ; https://spec.openapis.org/oas/ (all unverified candidates; useful for 2.2, 5.5).
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-10-27: no [x] items; 2.1 and 2.2 have no framework choice or lab notes.
