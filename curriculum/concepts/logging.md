---
repo: ata-unit-two-project (EmployeeService audit log, TASK_2); ata-unit-three-project (Lambda handlers log request JSON)
activity: 07 Unit Two Project; 11 Unit Three Project; 20 Unit Five Project
concepts: [C59]
gap_types: [Definitional, Assumed prerequisite, Tradeoff, Debugging]
status: draft
---

# Logging (Log4j 2)
**Source:** none taught. First required by P2 test `employeePaycheckLogsInfo_TASK_2` · **Tags:** [ADDED] · **Gap type:** Definitional, Assumed prerequisite, Tradeoff, Debugging

> **Gap note:** C59 is never introduced. P2 (module 07) *grades* a log line without any lesson on logging.

## The problem it solves
A deployed service has no console you can watch. When a customer says "my request failed at 2:14pm", the only evidence
is whatever the code wrote down. `System.out.println` can't be filtered by severity, carries no timestamp or class name,
and can't be turned down in production. A **logger** writes structured, leveled, timestamped records to a configurable
destination (console, file, or CloudWatch).

## Definition
- **Logger:** an object per class, `private static final Logger log = LogManager.getLogger();`
  (Log4j 2: `org.apache.logging.log4j`).
- **Levels**, from least to most severe: `TRACE` < `DEBUG` < `INFO` < `WARN` < `ERROR` (< `FATAL`). Configuration sets a
  threshold, and anything below it is dropped.
  - `DEBUG`: details for developers. `INFO`: normal notable events. `WARN`: something odd but handled. `ERROR`: an
    operation failed.
- **Pass the exception:** `log.error("Failed to load order {}", id, e);` keeps the stack trace.
- **Parameterized messages:** `log.info("User {} viewed {}", a, b)` only builds the string if INFO is enabled.
- **Audit log:** an `INFO` record of *who did what*, kept for security and compliance.
- **Config:** `log4j2.xml` sets the levels, the format (pattern), and the destination (appender).
- On **AWS Lambda**, anything written to stdout or by `context.getLogger()` goes to CloudWatch Logs.

## Mental model
Logging is the service's **flight recorder**. Levels are the **volume knob**: turn it up (DEBUG) while investigating,
down (INFO/WARN) in normal operation. Write what you would want to read **after a crash, with no debugger**.

## Minimal example
```java
public class RefundService {
    private static final Logger log = LogManager.getLogger();

    public Refund refund(String orderId, String requester) {
        log.debug("refund requested orderId={} requester={}", orderId, requester);
        try {
            Refund r = processor.refund(orderId);
            log.info("Audit: {} refunded order {} amount={}", requester, orderId, r.getAmount());
            return r;
        } catch (PaymentException e) {
            log.error("Refund failed orderId={}", orderId, e);      // exception last, keeps the stack trace
            throw new RefundFailedException(orderId, e);
        }
    }
}
```

## When to use it
- At boundaries: incoming requests, outgoing calls, and results.
- Every caught exception you don't rethrow (otherwise it vanishes).
- Audit events: who accessed or changed sensitive data.

## When NOT to use it / alternatives
- **Never log secrets or personal data**: passwords, tokens, credentials, full payment details, or full environment
  variable dumps.
- Don't log inside tight loops at INFO. It floods storage and costs money.
- For numeric health signals (latency, error rate), use **metrics**. Logs are for events.

## Common mistakes
- `log.error("failed: " + e.getMessage())`, which drops the stack trace. Pass `e` as the last argument.
- Logging *and* rethrowing at every layer, so one failure prints five stack traces.
- String concatenation at DEBUG level in hot paths (it's built even when DEBUG is off). Use `{}` placeholders.
- Leaving `System.out.println` debugging in committed code.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 07 Unit Two Project**: `EmployeeService` must log an audit line. The test verifies
  `logger.info(matches("Audit: User .* viewed employee .* paycheck information"))` by mocking `LogManager` statically
  (see [mocking](mocking.md)). The service also logs `log.error("Exception occurred", e)`.
- [ACTIVITY] **ATA 07** Lambda handlers (e.g. `ViewEmployeePayCheck`) use `context.getLogger()` and log
  `"ENVIRONMENT VARIABLES: " + gson.toJson(System.getenv())`.
  **Flag (security):** on AWS Lambda the environment includes `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and
  `AWS_SESSION_TOKEN`, so this writes temporary credentials to CloudWatch. It comes from the AWS sample template. Fine in a
  sandbox lab, never in real code. The source is left unchanged (it runs) but **don't copy this pattern**.
- [ACTIVITY] **ATA 11 Unit Three Project**: every handler starts with "Logging the request json to make debugging
  easier." (`log.info(gson.toJson(input))`). Useful, but request bodies can contain personal data. In production, redact
  or log at DEBUG.

## Check yourself
1. Order these levels from least to most severe: WARN, DEBUG, ERROR, INFO.
2. What's lost with `log.error("oops " + e.getMessage())`?
3. Why is `{}` better than `+` in `log.debug("x=" + x)`?
4. Name two things that must never be logged.
5. What's an audit log for?

<details><summary>Answers</summary>

1. DEBUG < INFO < WARN < ERROR.
2. The stack trace and the exception type. Pass `e` as the last argument.
3. The string is only built if DEBUG is enabled, so there's no wasted work in production.
4. Any two of: credentials/tokens/keys, passwords, payment card numbers, personal data, full environment dumps.
5. A permanent record of who accessed or changed what, for security investigations and compliance.
</details>
