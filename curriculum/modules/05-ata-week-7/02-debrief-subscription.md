---
repo: ata-week-7
activity: Mocks/Subscription
concepts: [C05, C08, C20, C21, C25, C29, C34, C39, C40, C41, C42, C43, C72, C18]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — Mocks/Subscription
**Source:** ata-week-7 / Mocks/Subscription · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [05](00-module.md)

## What you built
Converted a test that used real DAOs into a Mockito test: `@Mock CustomerDao`, `@Mock EmailService`,
`@InjectMocks EmailServiceClient`, a `when(customerDao.getCustomer(...)).thenReturn(customer)` stub, and a
`verify(emailService).sendEmail(email, message)`.

## Why it was designed this way
[ADDED] The commented-out lines show the "before" (`new CustomerDao()`, `customerDao.createCustomer(customer)`) next to the
"after". You see exactly what each annotation replaces.

## What to notice
- `@InjectMocks` calls `new EmailServiceClient(emailService, customerDao)` for you, which works only because the class takes its
  dependencies in its constructor ([dependency-injection](../../concepts/dependency-injection.md)).
- `verify` asserts a side effect (an email was sent) that has no return value to check.
- "NOTE: DO NOT CHANGE THIS NEXT LINE": the call under test stays the same, and only the setup changes.

## Where people get stuck
- Forgetting to initialize mocks, so fields are `null`.
- The verify message must match the exact `String.format` output.

## Flags in the source
- `initMocks(this)` is deprecated; prefer `openMocks(this)` or `@ExtendWith(MockitoExtension.class)`.

## Connects forward
P2's integration tests use `mock(...)`, `spy`, and even `mockStatic`. Modules 12, 17, and 19 mock DAOs and cache clients.
