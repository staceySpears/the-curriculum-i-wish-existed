---
repo: datastruct-activity-modifying-arrays (first Gradle repo); every repo after
activity: F13 onward; every ATA activity
concepts: [C01, C118]
gap_types: [Definitional, Procedural, Debugging, Assumed prerequisite]
status: draft
---

# Gradle and third-party libraries
**Source:** F13 `build.gradle` (Apache Commons `ArrayUtils`), every ATA README · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural, Debugging, Assumed prerequisite

## The problem it solves
Real projects use code other people wrote (JSON parsing, testing, AWS clients), and that code depends on still more
code. Downloading the right versions of all of it by hand, putting it on the classpath, compiling, running tests, and
packaging — the same way on every machine — is error-prone. A **build tool** writes all of that down once and does it
for you.

## Definition
- **Gradle** reads `build.gradle` (and `settings.gradle` for multi-project builds) and runs **tasks**: `build`,
  `test`, `run`, `clean`, plus custom ones.
- **`./gradlew`** is the Gradle *wrapper*, a script checked into the repo that downloads the exact Gradle version the
  project expects. Always use it instead of a globally installed `gradle`.
- **Dependency:** a library declared by coordinates `group:name:version`, e.g.
  `implementation 'com.fasterxml.jackson.core:jackson-databind:2.13.0'`. Gradle downloads it (and its own dependencies,
  called *transitive* dependencies) from a repository such as Maven Central.
- **Configurations:** `implementation` (needed to compile and run), `testImplementation` (tests only).
- **Multi-project build:** one root with subprojects. ATA repos list one task per activity, e.g.
  `./gradlew -q :Comparable:UserPageVisit:test` (names vary by repo).

## Mental model
`build.gradle` is a **recipe card**, Maven Central is the **grocery store**, and `./gradlew test` is "go shopping,
then cook". If the recipe card is wrong (bad coordinates, wrong version), the error happens while shopping, before
any of your code compiles.

## Minimal example
```groovy
// build.gradle
plugins { id 'java'; id 'application' }
repositories { mavenCentral() }
dependencies {
    implementation 'org.apache.commons:commons-lang3:3.12.0'
    testImplementation 'org.junit.jupiter:junit-jupiter:5.8.2'
}
application { mainClass = 'com.example.Main' }
test { useJUnitPlatform() }
```
```java
import org.apache.commons.lang3.ArrayUtils;
int[] r = ArrayUtils.removeElement(new int[]{3, 1, 3}, 3);   // [1, 3] — removes FIRST occurrence
```
```
$ ./gradlew test          # compile + run all tests
$ ./gradlew run           # run mainClass
$ ./gradlew tasks         # list everything you can run
$ ./gradlew clean build   # start fresh
```

## When to use it
- Any project with dependencies or tests, which from F13 on is every one.
- Use a library when the problem is solved, well-tested, and not the point of your exercise.

## When NOT to use it / alternatives
- Single-file experiments: plain `javac`/`java` ([running-java](running-java.md)) or `jshell`.
- Don't add a library to save five lines. Every dependency brings updates, security patches, and size. F13 makes you do
  Exercises 1–6 *without* `ArrayUtils` so you understand what it does before you lean on it.
- **Maven** (`pom.xml`) is the other common Java build tool. Same ideas, different file.

## Common mistakes
- Running a test from the IDE without Gradle sync, so the IDE can't see the libraries ("package does not exist"). Fix:
  reload the Gradle project.
- Running `gradle` instead of `./gradlew` and getting a different version.
- Putting a test library under `implementation`, or a needed library under `testImplementation`.
- Ignoring the first error in a long Gradle output. Scroll up to the first `FAILED` or `error:`.
- On macOS/Linux, `permission denied: ./gradlew` → `chmod +x gradlew`.

## How it shows up in this boot camp
- [ACTIVITY] **F13** is the first repo with `build.gradle`/`gradlew`, and the first to use a library: "Complete the
  Following Exercises (1-6) WITHOUT using ArrayUtils … (7 and 8) USING ArrayUtils". Exercise Eight's hint: "You should
  be able to do this using two different ArrayUtils methods together…".
- [ACTIVITY] **F24, F26, F27, F29** depend on `jackson-databind` for JSON.
- [ACTIVITY] Every **ATA root README** is a list of `./gradlew` commands, one per activity, plus "Follow the instructions
  on lms.kenzie.academy". ATA builds also run Checkstyle ([git-and-workflow](git-and-workflow.md)).
- [ACTIVITY] Copy-paste errors in those READMEs (ATA 01 and 03, see inventory flags 1–2) are why you should run
  `./gradlew tasks` instead of trusting the list.

## Check yourself
1. Why commit `gradlew` and `gradle/wrapper/` but not the `build/` folder?
2. What's the difference between `implementation` and `testImplementation`?
3. Your test class can't find `org.junit.jupiter.api.Test` in IntelliJ, but `./gradlew test` works. What's wrong?
4. Why did F13 forbid `ArrayUtils` for the first six exercises?

<details><summary>Answers</summary>

1. The wrapper pins the Gradle version so every machine builds the same way. `build/` is generated output that can be
   recreated.
2. `implementation` is on the classpath for main code and tests. `testImplementation` is only for compiling and
   running tests.
3. The IDE hasn't synced the Gradle project. Reload it so the IDE picks up the dependencies.
4. To make you understand the operations (copying, shifting, reversing) before using a library that hides them.
</details>
