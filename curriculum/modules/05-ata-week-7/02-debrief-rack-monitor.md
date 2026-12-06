---
repo: ata-week-7
activity: GroupWork/RackMonitor
concepts: [C05, C08, C20, C21, C25, C29, C34, C39, C40, C41, C42, C43, C72, C18]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Debrief — GroupWork/RackMonitor
**Source:** ata-week-7 / GroupWork/RackMonitor · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [05](00-module.md)

## What you built
Unit tests (and fixes) for `RackMonitor` using mocked `WingnutClient` and `WarrantyClient`: replace unhealthy servers,
inspect shaky ones, translate client exceptions, and file each incident once.

## Why it was designed this way
[ADDED] A realistic service with two remote dependencies, three exception types, and state across calls. It pulls together
everything in the module.

## What to notice
- `verifyNoDependencyCalls` and `monitorRacks_withOneHealthyServer_makesNoCalls`: assert what *didn't* happen
  (`verifyNoInteractions`).
- Exception translation: client exceptions become `RackMonitorDependencyException`/`RackMonitorException`, so callers never see
  Wingnut types.
- `monitorRacks_withMultipleServerCalls_createsOneIncident`: `HealthIncident` is immutable with `equals`/`hashCode`, so a `Set`
  de-duplicates repeated reports.
- Every server has a warranty, "even if it's the nullWarranty" (the null-object pattern instead of `null`).

## Where people get stuck
- Mutable incident fields breaking set membership.
- Over-verifying internal calls, so tests break on refactors.

## Flags in the source
- Learner note "Q&A with Luke/Behzod on 03.14.22" in a test comment.

## Connects forward
Exception translation across layers (C42) is how every later service hides its storage details.
