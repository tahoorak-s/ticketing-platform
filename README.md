# CodeInvestigate Showcase Repository: Helpdesk Demo

A small, dependency-light Python repository designed to exercise CodeInvestigate's
current repository analysis, retrieval, graph investigation, evidence validation,
and explanation workflow.

## What the project does

This is a fictional customer-support ticket application. It can create, update,
and close support tickets; classify requests; assign support agents; calculate
response targets; search a small knowledge base; prepare notifications; and
generate operational summaries.

All storage and notifications are simulated in memory. No credentials, network
services, database, or real customer data are used.

## Repository structure

```text
helpdesk/
├── __init__.py
├── classification.py
├── demo.py
├── knowledge.py
├── models.py
├── notifications.py
├── reports.py
├── routing.py
├── security.py
├── storage.py
├── tickets.py
└── validation.py
```

## Run the sample application

From this directory:

```bash
python -m helpdesk.demo
```

The project uses only the Python standard library.

## Load it into CodeInvestigate

1. Extract this ZIP.
2. In CodeInvestigate, select the extracted `codeinvestigate_showcase` folder as the local repository.
3. Run repository analysis/indexing.
4. Ask the suggested questions below one at a time.

## Suggested investigation questions

### Function explanation
- Explain the `create_ticket` function and describe the main steps it performs.
- What does `calculate_priority` do, and which inputs affect its result?

### Execution flow
- Show the execution flow starting from `create_ticket`.
- Trace the flow starting from `close_ticket`.

### Caller analysis
- Which functions call `save_ticket`?
- Which functions call `notify_customer`?

### Dependency analysis
- What imports and internal module dependencies does `helpdesk.tickets` have?
- Which modules does `helpdesk.reports` depend on?

### Architecture overview
- Give an architecture overview of the helpdesk repository and explain the responsibility of each module.
- What are the main components of this application?

### Change-impact analysis
- What functions may be affected if `calculate_priority` is modified?
- What could be affected if `save_ticket` changes its storage behavior?

### Security-oriented investigation
- Find the code related to input sanitization and contact-detail redaction.
- Review the security-relevant handling of customer messages.

## Demo sequence recommendation

For a short live demonstration, use these questions in order:

1. Explain `create_ticket`.
2. Show the execution flow starting from `create_ticket`.
3. Which functions call `save_ticket`?
4. What imports and internal module dependencies does `helpdesk.tickets` have?
5. What functions may be affected if `calculate_priority` is modified?
6. Find the code related to input sanitization and contact-detail redaction.
7. Give an architecture overview of the repository.

## Important compatibility notes

- The project intentionally uses unique function names to make the current
  name-based call resolver's results easier to interpret.
- Internal imports use fully qualified package paths such as
  `helpdesk.validation`, matching the repository graph builder's module index.
- The source is deliberately organized into small modules and explicit
  function-to-function calls so AST extraction and graph relationships are visible.
- The security-related functions are illustrative input-handling examples;
  this repository is not intended as a security benchmark.
- Retrieval ranking is model-dependent. If a query retrieves an unexpected
  function, try the more specific wording shown above.
