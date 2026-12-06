---
repo: realworld-activity-exceptions (reads fortunes.txt); realworld-assessment-working-with-files (first full)
activity: F25 pickFortune, F28 readCSVLines/saveToMultidimensionalArray; ATA 02 SubscribeAndSave (FileStorage), 17 FileValidator
concepts: [C115]
gap_types: [Procedural, Debugging]
status: draft
---

# Reading files and parsing CSV
**Source:** F28 Main (`austin_weather.csv`), F25 `fortunes.txt` · **Tags:** [ADDED] · **Gap type:** Procedural, Debugging

## The problem it solves
Data that only lives in variables disappears when the program ends, and real data (weather records, logs, exports)
usually arrives as files. You need to read a file reliably, break each line into fields, and cope with files that are
missing or malformed.

## Definition
- **Path:** where the file is. A **relative** path is resolved against the **working directory** (for Gradle, usually
  the project folder), not against the `.java` file.
- Reading APIs (`java.nio.file.Files`):
  - `Files.readString(Path)` → whole file as one String.
  - `Files.readAllLines(Path)` → `List<String>`, one per line.
  - `Files.newBufferedReader(Path)` → read line by line (for large files).
  All throw the checked `IOException`.
- **CSV:** comma-separated values. The first line is often a **header** naming the columns.
- **Parsing a line:** `line.split(",")` → `String[]` of fields, then convert each with `Integer.parseInt`, etc.

## Mental model
Reading a file is **two separate jobs**: (1) get the lines out of the file (I/O, which can fail with `IOException`),
and (2) turn each line into structured data (parsing, which can fail with `NumberFormatException` or a wrong field
count). Keep them in separate methods so each can be tested and fail on its own.

## Minimal example
```java
import java.nio.file.*;
import java.io.IOException;
import java.util.*;

public static List<String> readLines(String file) throws IOException {
    return Files.readAllLines(Path.of(file));
}

public static String[][] toTable(List<String> lines) {
    List<String> rows = lines.subList(1, lines.size());       // drop header
    String[][] table = new String[rows.size()][];
    for (int r = 0; r < rows.size(); r++) {
        table[r] = rows.get(r).split(",", -1);                 // -1 keeps empty trailing fields
    }
    return table;
}

try {
    String[][] t = toTable(readLines("scores.csv"));
    System.out.println(t[0][1]);
} catch (IOException e) {
    System.out.println("Could not read scores.csv: " + e.getMessage());
}
```

## When to use it
- Small to medium local data files, configuration, fixtures for tests.
- `readAllLines` when the file fits comfortably in memory. A buffered reader when it might not.

## When NOT to use it / alternatives
- **Real-world CSV** has quoted fields containing commas (`"Austin, TX",72`). `split(",")` breaks on those. Use a CSV
  library such as Jackson's `jackson-dataformat-csv`, which is already a dependency in the F24/F26 builds.
- Structured nested data → JSON ([http-and-json](http-and-json.md)).
- Data many users share, or query → a database (ATA Module 09 onward, [dynamodb](dynamodb.md)).

## Common mistakes
- A relative path that works in the IDE but not from Gradle (or the reverse), because the working directories differ.
  Print `Path.of("x").toAbsolutePath()` to see where it's looking.
- Forgetting to skip the header, so `parseInt("Date")` throws.
- Not closing readers. Use try-with-resources, or the `Files.read…` helpers that close for you.
- Assuming every line has the same number of fields.

## How it shows up in this boot camp
- [ACTIVITY] **F25** reads `fortunes.txt` with provided `BufferedReader` code ("open the file / read File Line By Line /
  close the input stream").
- [ACTIVITY] **F28** "removes the CSV header from the array of lines" (provided, "DO NOT MODIFY THIS METHOD"), uses
  `Files.readString(path)` to "read in the file and return its contents", then "create a multidimensional array with
  numRows rows and numColumns columns / use a nested loop" (see [arrays](arrays.md) §2-D). Tests include
  `testReadCSVFromFile` against `austin_weather_test.csv`.
- [ACTIVITY] **ATA 02 SubscribeAndSave** has a `FileStorage` layer. **ATA 17 Streams/FileValidator** processes file
  lists both with loops and with streams.

## Check yourself
1. Your program throws `NoSuchFileException: data.csv` when run with Gradle but works in the IDE. Why?
2. Why separate "read lines" from "parse lines"?
3. What goes wrong when you `split(",")` the line `"Smith, Jr.",42`?
4. Why does `Files.readAllLines` force you to handle `IOException`?

<details><summary>Answers</summary>

1. The relative path is resolved against a different working directory. Print the absolute path, then fix the path or
   the run configuration.
2. Each can fail differently and be tested on its own. You can test parsing with in-memory strings, no file needed.
3. You get three fields (`"Smith`, ` Jr."`, `42`) instead of two. Quoted CSV needs a real parser.
4. `IOException` is checked: missing files and permission errors are expected failures the caller must plan for.
</details>
