---
repo: ata-week-2 GroupWork/SubscribeAndSave (first); unit projects; ata-week-14/16/17/28
activity: 02 SubscribeAndSave, 05 RackMonitor (clients), 07, 09 DynamoDB activities, 11, 12 caching DAOs, 13 EventPlanner, 15, 20
concepts: [C62, C63, C64, C71, C72]
gap_types: [Definitional, Contextual, Tradeoff, Assumed prerequisite]
status: draft
---

# Layered architecture: Activity / Service → DAO → storage, and clients
**Source:** ATA 02 SubscribeAndSave (Service → DAO → FileStorage); ATA 13 EventPlanner README ("Activity–DAO–DynamoDBMapper pattern") · **Tags:** [ADDED] (pattern name from [ACTIVITY]) · **Gap type:** Definitional, Contextual, Tradeoff, Assumed prerequisite

## The problem it solves
When request handling, business rules, and database code are mixed in one method, changing the database means
rewriting business logic, testing a rule needs a real database, and nobody can find anything. Layers give each kind
of concern its own place and a single direction of dependency.

## Definition
- **Layer:** a group of classes with one kind of responsibility. It may call only the layer below it.

| Layer | Responsibility | Names in the repos |
|---|---|---|
| Entry / API | receive a request, validate shape, convert to/from models | **Activity** (one class per API operation), Controller (Spring), Lambda handler, `*DebugUtil` CLI |
| Service | business rules, orchestration | `*Service` |
| Data access | read/write one kind of stored entity | **DAO** (data access object), Repository (Spring Data) |
| Storage | the actual store | file, DynamoDB, Redis |

- **Activity class** *(ATA vocabulary; not an Android Activity)*: one class per API operation, e.g.
  `CreateExpenseActivity`, with a single `handleRequest` method. ATA uses Activity → DAO directly when there's no
  separate business logic.
- **DAO:** hides *how* data is stored behind methods like `getSubscription(id)` and `saveEvent(event)`.
- **Client class:** wraps a remote service (`StockExchangeClient`, `WingnutClient`) so the rest of the code calls a Java
  method, not HTTP.
- **Single responsibility principle:** a class should have one reason to change.

## Mental model
A **restaurant**: the waiter (Activity/Controller) takes orders and never cooks. The chef (Service) applies recipes and
never goes to the market. The pantry manager (DAO) knows where every ingredient is kept. The supplier (client) is called
on the phone. Swap the pantry for a bigger one and the chef doesn't notice.

## Minimal example
```java
// DAO: only storage
public class NoteDao {
    private final Map<String, Note> table = new HashMap<>();   // pretend database
    public Optional<Note> get(String id) { return Optional.ofNullable(table.get(id)); }
    public void save(Note n) { table.put(n.getId(), n); }
}

// Service: rules
public class NoteService {
    private final NoteDao dao;
    public NoteService(NoteDao dao) { this.dao = dao; }
    public Note pin(String id) {
        Note n = dao.get(id).orElseThrow(() -> new NoteNotFoundException(id));
        if (n.isArchived()) throw new IllegalStateException("cannot pin archived note");
        n.setPinned(true);
        dao.save(n);
        return n;
    }
}

// Activity: one operation, request in → response out
public class PinNoteActivity {
    private final NoteService service;
    public PinNoteActivity(NoteService service) { this.service = service; }
    public PinNoteResponse handleRequest(PinNoteRequest req) {
        return new PinNoteResponse(service.pin(req.getNoteId()).getId());
    }
}
```

## When to use it
- Any service that stores data and serves requests, which is every ATA project.
- Put a DAO interface in front of storage when you might swap or wrap it (caching, Modules 12/19) or need to mock it
  ([mocking](mocking.md)).

## When NOT to use it / alternatives
- Tiny scripts: three layers for 50 lines is ceremony.
- If a "service" only forwards calls to the DAO, skip it. ATA's Activity → DAO directly is that simplification.
- Other styles exist (hexagonal / ports-and-adapters, event-driven), but they share the core idea: keep business rules
  away from I/O.

## Common mistakes
- Layer skipping in the wrong direction: a DAO calling a service, or an Activity building database queries.
- Leaking storage types (DynamoDB models, `StorageException`) up into the API. Translate them
  ([exceptions](exceptions.md), [dtos-and-models](dtos-and-models.md)).
- "God services" holding every rule for every entity.
- DAOs returning `null` for not-found without a documented policy ([optional-and-null](optional-and-null.md)).

## How it shows up in this boot camp
- [ACTIVITY] **ATA 02 SubscribeAndSave**: `SubscriptionDebugUtil` → `SubscriptionService` ("Subscriptions can only be
  made for valid amazon products by valid amazon customers") → `SubscriptionDAO` ("Provides read and write capability")
  → `SubscriptionFileStorage` ("Subscription data store that is file based"). All of it appears in week 2, before any
  lesson defines layering (trap C62/C63).
- [ACTIVITY] **ATA 05** `StockExchangeClient`, `WingnutClient`: client classes, mocked in tests.
- [ACTIVITY] **ATA 07** and **ATA 11**: Activity classes per operation. The **ATA 13 EventPlanner README** names the
  "Activity–DAO–DynamoDBMapper pattern".
- [ACTIVITY] **ATA 12/19/20**: caching DAOs that wrap plain DAOs behind one interface (Bridge B08, [caching](caching.md)).
- [ACTIVITY] **ATA 13+ Spring**: Controller → Service → Repository is the same layering with annotations (Bridge B10,
  [spring-boot](spring-boot.md)).

## Check yourself
1. Where does "subscriptions are only allowed for SNS-eligible products" belong: Activity, Service, or DAO?
2. Why shouldn't an Activity catch `AmazonDynamoDBException` directly?
3. What's an "Activity" in ATA vocabulary?
4. What does putting a DAO behind an interface let you do later?

<details><summary>Answers</summary>

1. Service: it's a business rule.
2. That ties the API layer to a storage technology. The DAO should translate storage failures into a domain or
   data-layer exception.
3. A class representing one API operation, with a single request-handling method.
4. Swap the implementation (file → DynamoDB), wrap it (a caching DAO), or mock it in tests, without changing callers.
</details>
