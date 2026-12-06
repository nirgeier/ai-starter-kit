# Lab 3 — Architecture and API: models, prompts and structured outputs

**Time:** 5 hours · 1.5 h instruction + 3.5 h hands-on
**Deliverable:** the assistant calls a model through the service with streaming,
a versioned prompt and a validated structured output.

The mock provider keeps every test offline. A real provider is optional and
must never be required for CI.

## Tasks

1. **Baseline.** Run `pytest` and `GET /health`. Record the starting state.
2. **Service contract.** Read `AIService`, `ModelProvider` and the HTTP handlers.
   Confirm that handlers never import a provider SDK and that keys stay on the
   server.
3. **Real adapter.** Implement `AnthropicProvider.complete` and `.stream` in
   `src/support_assistant/services/providers/anthropic_adapter.py` against the
   current SDK. Read `model`, timeout and key from configuration. Map provider
   failures to `ProviderError` and never log the key.
4. **Streaming.** Implement `AIService.stream_ticket` and wire
   `POST /api/tickets/{id}/extract/stream`. Measure time to first chunk and total
   duration separately. Show loading, partial content, completion and error
   states; never act on a partial answer.
5. **Prompts.** Create `prompts/extract_ticket_v2.md` for tickets with missing
   information. Run v1 and v2 on the same five tickets, keep expected vs actual
   output, and change one factor at a time.
6. **Structured output.** Validate schema and business rules in code. Test an
   invalid schema, an unknown category, a refusal and a truncated answer.
   Distinguish `success`, `refusal`, `incomplete`, `validation_error` and
   `provider_error`; never return invented business fields on failure.
7. **Failure lab.** Simulate a provider `503` and a valid-looking response with an
   unknown customer id. Both must stop before any business action. Capture the
   mocked payload, retry count, deadline, validation result and a redacted log.

## Acceptance

- Streaming works and cancellation or failure is visible.
- Retries are bounded and never retry invalid input or authorization failures.
- Output is validated before use; a failure triggers no business action.
- Prompt versions and model configuration are recorded with the decision.
- No secrets, API keys or real customer data in code, logs or git.
