# Java gRPC demonstration

A developer should be able to build a Java server and client, make a call, see the correct reply and understand what happens when a call fails.

## Requirements from product/requirements.md

| ID | Source | Required outcome |
|---|---|---|
| R1 | Item 1 | Serve at least one RPC and respond correctly to multiple concurrent calls. |
| R2 | Item 2 | Send requests from a client and receive server responses. |
| R3 | Item 3 | Define the service, request and response messages in Protocol Buffers. |
| R4 | Item 4 | Handle invalid requests, server failures and network problems on both sides. |
| R5 | Technical requirements | Use Java and the official gRPC Java library for both components. |
| R6 | Technical requirements | Document how to build and run both components. |

## Proposed scope for signoff

Use one unary greeting RPC and a command-line client. Run locally on loopback with plaintext and synthetic names only. Plaintext exposes traffic if used beyond this boundary. Two overlapping calls demonstrate concurrency without establishing a throughput target. The greeting, error codes, time limits and local setup below are proposed acceptance choices. The source leaves these details open.

## Acceptance checks

| ID | Covers | Procedure and expected result |
|---|---|---|
| AT1 | R3, R5 | Build from a clean checkout using the documented wrapper. Verify both Java components compile against the same generated service and message types and use official gRPC Java dependencies. |
| AT2 | R1, R2, R3 | Start the server and run the client with Ada. The client prints `Hello, Ada!` and exits successfully. Repeat with Lin and verify `Hello, Lin!`. |
| AT3 | R1, R2 | Hold the first handler with a test barrier until a second distinct call enters. Both handlers must reach the barrier within five seconds. Release both and verify each caller receives its own greeting exactly once. |
| AT4 | R4 | Send empty and whitespace-only names. The server returns `INVALID_ARGUMENT`. The client reports the status and exits nonzero. A subsequent valid call succeeds. |
| AT5 | R4 | Inject a handler exception in a test. The server returns `INTERNAL` without exposing exception details. The client reports failure and exits nonzero. The next valid call succeeds. |
| AT6 | R4 | Call an unused loopback port with a five-second RPC deadline. The client reports `UNAVAILABLE` or `DEADLINE_EXCEEDED` and exits nonzero within ten seconds. Separately disconnect a client mid-call. Verify the server releases the cancelled call and serves the next request. |
| AT7 | R6 | Follow the documented prerequisites, build, server start, client invocation and shutdown steps from a clean checkout. Confirm the sample output matches AT2 and the server can restart on the same port. |

Use test-only controls for overlap and failure injection. Avoid logging request data or secrets. Select Java and build tool versions during design and obtain dependency approval before adding packages.

## Review evidence

- Working-tree input SHA-256 from Python hashlib (exit 0) was `30a5a90b2244b13fa4e2a6a6cca63711f1eed6c4e85c1a40a358a071e09eff0d`. The initial shasum attempt failed during locale initialization.
- Reviewed the source against AGENTS.md, standards/core.md, standards/java.md and workflows/protocol.md. All four numbered items and both technical outcomes have acceptance coverage.
- **PASS for requirements coverage.** No blockers to human review. Acceptance checks are planned and have not run. Human approval is pending.
