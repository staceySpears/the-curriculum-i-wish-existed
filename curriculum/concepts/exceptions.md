---
repo: realworld-activity-exceptions (first); realworld-assessment-working-with-files; ata-week-7 HandlingExceptions/*; ata-week-2 SubscribeAndSave
activity: F25, F28; ATA 02 SubscribeAndSave, 05 Bank, 05 Cookies, 05 RackMonitor, 06 Fulfillment, 07 project, 09 Serialization
concepts: [C39, C40, C41, C42]
gap_types: [Definitional, Contextual, Tradeoff, Conceptual bridge]
status: draft
---

# Exceptions: checked vs unchecked, custom, catch vs propagate, translation
**Source:** F25 Main, F28 Main; ATA 05 HandlingExceptions/Bank, Cookies · **Tags:** [ADDED] · **Gap type:** Definitional, Contextual, Tradeoff, Conceptual bridge

## The problem it solves
Things go wrong: a file is missing, the user typed "abc", the account is short of money. Returning error codes means
every caller must remember to check, and the normal path gets cluttered with checks. **Exceptions** separate the
error path from the normal path, and they make an unhandled failure impossible to miss.

## Definition
- An **exception** is an object (subclass of `Throwable`) that is **thrown** to abort the current method and travel up
  the call stack until something **catches** it.
- **Checked** exceptions (subclasses of `Exception` but not of `RuntimeException`): the compiler forces callers to
  `catch` them or declare `throws`. Examples: `IOException`, your `InsufficientFundsException extends Exception`.
- **Unchecked** (`RuntimeException` and subclasses): no compiler enforcement. Examples: `IllegalArgumentException`,
  `NullPointerException`, `NumberFormatException`.
- `try { … } catch (Type e) { … } finally { … }`. `finally` always runs. **try-with-resources**
  `try (var r = open()) { … }` closes `r` automatically.
- **Custom exception:** `class CustomEmptyStringException extends Exception { CustomEmptyStringException(String m) { super(m); } }`.
- **Propagate:** don't catch; let it go up (declare `throws` if it's checked).
- **Translate / wrap:** catch a low-level exception and throw one that fits your layer, passing the original as the
  **cause**: `throw new OrderSerializationException("bad order JSON", e);`.

## Mental model
An exception is a **fire alarm**. Whoever is best placed to deal with the fire handles it, which is not necessarily
the room where it started. A method should catch only what it can actually *do something about* (retry, use a
default, re-prompt the user, or translate into its own vocabulary). Otherwise, let it rise.

Choosing checked vs unchecked:
- **Unchecked** for **programming errors** the caller could have avoided (null argument, bad index).
- **Checked** for **expected failures** the caller must plan for (file missing, insufficient funds).

## Minimal example
```java
public class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String msg) { super(msg); }
}

public class Wallet {
    private double cash;
    public void spend(double amount) throws InsufficientFundsException {
        if (amount <= 0) throw new IllegalArgumentException("amount must be positive: " + amount); // caller bug
        if (amount > cash) throw new InsufficientFundsException("need " + amount + ", have " + cash); // business rule
        cash -= amount;
    }
}

// Caller that can actually handle it:
try {
    wallet.spend(price);
    System.out.println("Paid.");
} catch (InsufficientFundsException e) {
    System.out.println("Payment failed: " + e.getMessage());
}

// Translation at a layer boundary, keeping the cause:
public Order load(String json) {
    try {
        return mapper.readValue(json, Order.class);
    } catch (JsonProcessingException e) {
        throw new OrderSerializationException("Could not parse order", e);
    }
}
```

## When to use it
- Throw when a method **can't do what its name promises**.
- Catch where you can recover or turn the failure into a user-facing message, typically at the top layer (UI,
  controller).
- Translate at layer boundaries, so a DAO's `JsonProcessingException` doesn't leak into the Activity layer.

## When NOT to use it / alternatives
- Not for normal control flow (looping until an exception). Exceptions are slow and hide intent.
- "Not found" is often better as `Optional` or an empty list ([optional-and-null](optional-and-null.md)).
- Expected, frequent "no" answers (is this input valid?) can return `boolean` ([input-validation](input-validation.md)).

## Common mistakes
- **Swallowing**: `catch (Exception e) { }`. The failure disappears and the program continues in a broken state.
- Catching `Exception` (too broad), which also catches bugs you wanted to see.
- Wrapping without the cause (`new MyException(e.getMessage())`), which loses the original stack trace.
- `e.printStackTrace()` as "handling".
- Declaring `throws Exception` on everything to silence the compiler.

## How it shows up in this boot camp
- [ACTIVITY] **F25**: "wrap the code inside the do-while loop with a try/catch block", "throw correct exception in method
  signature", "experiment with invalid input to decide which exception to use" (that's `NumberFormatException` from
  `Integer.parseInt`), "throw IllegalArgumentException if the number is invalid", and "define
  CustomEmptyStringException which extends Exception". *(Flag 19: one comment calls it `CustomWhiteSpaceException`.)*
- [ACTIVITY] **F28**: custom `InvalidWeekException` / `InvalidDayOfWeekException`. Catch `NumberFormatException` and
  print a message, then re-prompt.
- [ACTIVITY] **ATA 05 Bank**: custom checked exceptions (`InvalidInput`, `InsufficientFunds`) and a `Validator`.
  **ATA 05 Cookies**: *catch* size exceptions (the cookie is crumbled), *propagate* allergen exceptions, and *wrap* into
  `CookieProductionException`. All three decisions in one activity. **ATA 05 RackMonitor**: exception translation.
- [ACTIVITY] **ATA 02 SubscribeAndSave** already translates exceptions between layers (trap C42). **ATA 09
  Serialization/Order** wraps Jackson failures in `OrderSerializationException`.
- *Bridge B16:* Foundations throws and catches in one file. ATA 05 asks *which layer* should catch.

## Check yourself
1. `Integer.parseInt("abc")` throws what, and is it checked?
2. Your DAO catches `IOException`. Should it return `null`, rethrow as-is, or translate? Why?
3. What's lost with `throw new DataException(e.getMessage());`?
4. In ATA 05 Cookies, why are size problems caught but allergen problems propagated?

<details><summary>Answers</summary>

1. `NumberFormatException`, which is unchecked (a `RuntimeException`).
2. Translate into a data-layer exception with the cause attached. `null` hides the failure, and a raw `IOException`
   leaks storage details into callers.
3. The original exception's type and stack trace. Pass `e` as the cause.
4. A size failure has a local recovery (crumble it). An allergen failure is serious and the packager can't fix it, so a
   higher layer has to decide.
</details>
