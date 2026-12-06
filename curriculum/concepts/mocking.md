---
repo: ata-week-7 (Mocks/Portfolio, Mocks/Subscription, GroupWork/RackMonitor); ata-unit-two-project (mockStatic LogManager)
activity: 05 Portfolio, Subscription, RackMonitor; 07 Unit Two Project; 12 KenzieGaming; 17 ProductInventory; 19 Leaderboard; P4, P5
concepts: [C08]
gap_types: [Definitional, Procedural, Tradeoff, Conceptual bridge]
status: draft
---

# Mocking with Mockito
**Source:** ATA 05 Mocks/Subscription ("TODO: Add one additional 'verify' statement below…") · **Tags:** [ADDED] (concept), [ACTIVITY] (usages) · **Gap type:** Definitional, Procedural, Tradeoff, Conceptual bridge

## The problem it solves
You want to unit-test `EmailServiceClient`, but it calls a real `EmailService` (which would send email) and a real
`CustomerDao` (which needs a database). A test that sends real email or needs a live database is slow and flaky, and
when it fails you can't tell whose fault it was. A **mock** is a stand-in for a dependency. You script what it returns
and then check how it was called, so the test exercises **only the class under test**.

## Definition
- **Mock:** a fake object generated from an interface or class. Every method does nothing and returns a default
  (`null`, `0`, `false`, an empty collection) until you **stub** it.
- **Stub:** `when(dao.getCustomer("c1")).thenReturn(customer);` ("when called like this, return that").
  `thenThrow(new X())` makes it throw.
- **Verify:** `verify(emailService).sendEmail(addr, msg);` asserts that the call happened, with those arguments.
  Variants: `times(2)`, `never()`, `verifyNoInteractions(mock)`.
- **Argument matchers:** `any()`, `eq(x)`, `anyString()`. If one argument uses a matcher, all of them must.
- **Annotations:** `@Mock` creates a mock. `@InjectMocks` builds the class under test and passes the mocks into its
  constructor. They're activated by `MockitoAnnotations.openMocks(this)` in `@BeforeEach`, or by
  `@ExtendWith(MockitoExtension.class)` on the test class.
- **Spy:** a real object with selected methods stubbed (`Mockito.spy(obj)`). **`mockStatic`** stubs a static method
  inside a try-with-resources block (needs `mockito-inline`).

## Mental model
A mock is a **stunt double with a script and a notepad**. The script (`when…thenReturn`) says what to say when asked.
The notepad records every call, and `verify` reads it back afterward. The real actor (the database, the email server)
never shows up.

## Minimal example
```java
class CheckoutServiceTest {
    @Mock private PaymentGateway gateway;
    @Mock private OrderRepository orders;
    @InjectMocks private CheckoutService checkout;        // new CheckoutService(gateway, orders)

    @BeforeEach
    void setUp() { MockitoAnnotations.openMocks(this); }

    @Test
    void checkout_paymentApproved_savesOrder() {
        // GIVEN
        when(gateway.charge("card-1", 2500)).thenReturn(true);
        // WHEN
        boolean ok = checkout.checkout("card-1", 2500);
        // THEN
        assertTrue(ok);
        verify(orders).save(any(Order.class));            // the side effect happened
    }

    @Test
    void checkout_paymentDeclined_doesNotSave() {
        when(gateway.charge(anyString(), anyInt())).thenReturn(false);
        assertFalse(checkout.checkout("card-1", 2500));
        verify(orders, never()).save(any());
    }
}
```
This works only because `CheckoutService` **receives** its dependencies through its constructor. See
[dependency-injection](dependency-injection.md).

## When to use it
- A dependency does I/O (database, HTTP, email, clock, randomness) or is slow.
- You need to force rare paths: "what if the DAO throws?"
- You need to assert a side effect ("an email was sent") that has no return value.

## When NOT to use it / alternatives
- **Value objects and pure logic** (a `Money` class, a sorting helper): use the real thing.
- **Don't mock the class under test.** If you need to, the class is doing too much.
- Over-mocking ties tests to implementation details, so refactors break tests even when behavior is unchanged. Prefer
  verifying outcomes over verifying every internal call.
- To check that pieces work *together*, write an **integration test** instead. See [test-types](test-types.md).

## Common mistakes
- Creating `new CustomerDao()` inside the class under test, which leaves nowhere to inject a mock.
- Forgetting `openMocks`/`MockitoExtension`, so the fields stay `null` and every test throws a `NullPointerException`.
- Stubbing with different arguments than the code actually passes. The stub doesn't match and returns `null`.
- Mixing raw values and matchers: `when(x.f(any(), "a"))` throws `InvalidUseOfMatchersException`; write `eq("a")`.
- Leaving a `mockStatic` open (not closed), which leaks into other tests.

## How it shows up in this boot camp
- [ACTIVITY] **ATA 05 Mocks/Subscription**: every annotation is a "TODO: Something goes here" (`@Mock CustomerDao`,
  `@Mock EmailService`, `@InjectMocks EmailServiceClient`). The commented-out
  `new EmailServiceClient(emailService, customerDao)` shows exactly what `@InjectMocks` replaces, and the last TODO adds
  `verify(emailService).sendEmail(email, message)`.
  **Flag:** the setup calls `initMocks(this)`, which is deprecated since Mockito 3.4. Use `openMocks(this)` (and close it) or
  `@ExtendWith(MockitoExtension.class)`. It still works, so the code is left as is.
- [ACTIVITY] **ATA 05 Mocks/Portfolio** and **GroupWork/RackMonitor** (`verifyNoDependencyCalls`): asserting that a
  dependency was *not* touched.
- [ACTIVITY] **ATA 07 Unit Two Project**: `EmployeeServiceTest` uses `mockStatic(LogManager.class)` so it can verify
  log output (`employeePaycheckLogsInfo_TASK_2`), and `Mockito.spy`. This is advanced Mockito with no introduction in the
  source. See [logging](logging.md).
- [ACTIVITY] Later: **12 KenzieGaming** (mocked cache loader), **17 ProductInventory**, **19 Leaderboard** (mocked
  `CacheClient`), and the unit tests in P4/P5. *Bridge B01:* DI is what makes all of this possible.

## Check yourself
1. What does an un-stubbed mock method returning `List<String>` return?
2. `when` vs `verify`: which sets up the test and which asserts?
3. Why does `@InjectMocks` need the class to take its dependencies through the constructor (or setters)?
4. Name one thing you should *not* mock.
5. How do you assert that `emailService.sendEmail` was never called?

<details><summary>Answers</summary>

1. An empty list. Mockito returns empty collections, `0`, `false`, or `null`.
2. `when` arranges the test (GIVEN). `verify` asserts (THEN).
3. It can only pass mocks in through the constructor or setters it can see. A dependency created with `new` inside the
   class can't be replaced.
4. The class under test, simple value objects/DTOs, or pure functions.
5. `verify(emailService, never()).sendEmail(any(), any());`
</details>
