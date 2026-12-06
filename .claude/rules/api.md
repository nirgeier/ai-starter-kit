---
paths:
  - "src/support_assistant/api/**/*.py"
---
Validate request data before calling the service.
Return the existing error contract on invalid input.
Add a test for the rejected input; do not invent a success response.
Do not put provider SDK calls in HTTP handlers.
