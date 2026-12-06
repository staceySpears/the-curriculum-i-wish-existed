---
repo: intro-assessment-decision-making
activity: LifetimeSupply, FutureAge, TemperatureConversion
concepts: [C60, C108, C109]
gap_types: [Definitional, Debugging]
status: draft
---

# F04 — Decision Making (assessment)

**Source repo:** `intro-assessment-decision-making` · **Kind:** assessment (three programs) · **Prerequisites:** F03

## Why this module exists
[ADDED] The first programs that react to a user. You combine input, arithmetic, conditionals, and formatted output into something that behaves differently each run.

## Read first (pre-lessons)
- [console-input](../../concepts/console-input.md) — Scanner, nextLine vs nextInt, parsing text into numbers

## Revisit
- [variables-and-types](../../concepts/variables-and-types.md) — int vs double division (TemperatureConversion)
- [conditionals](../../concepts/conditionals.md) — c/C vs f/F branch

## The activity
[ACTIVITY] Three files in `src/`:
- **LifetimeSupply** — "Prompt the user for three things … The name of their favorite snack … The number of items … they would eat in a day … Their current age." Compute how many until age 100 ("There are 365 days in a year"). Print "Congratulations, you have won a lifetime supply of Snickers!" / "You will receive 2 Snickers per day, for a grand total of 51100 Snickers."
- **FutureAge** — "prompt for the year the user was born. Then prompt them for a year in the future … Calculate the two possible ages". Message: "You will be either NN or NN in YYYY".
- **TemperatureConversion** — "ask the user what unit they would like to convert to. f or c … Remember that they could enter a capital or lowercase letter!" Celsius→F: "Divide by 5, then multiply by 9, then add 32". F→C: "Subtract 32, then multiply by 5, then divide by 9". "Remember that in order to divide a number accurately, you must use a double!" Output like "22°C converted to Fahrenheit is 71.6°F".

## How to run it
Open the repo in IntelliJ IDEA and use **Run → Run 'Main'** (README: "To test, run the __main()__ method by going to the __Run__ menu"). There are no tests and no Gradle build: you check the console output against the expected output written in the comments. Without an IDE: `javac src/Main.java -d out && java -cp out Main`. Each file has its own `main`; run them one at a time (right-click the file → Run).

## Module notes
[ADDED] This is an assessment, so no hints beyond the comments. Order: read input → compute → build the message → print. Keeping those four steps separate (even just as blocks of code) is what methods formalize in F09.

## Flags in the source
- TemperatureConversion: "print your answer to the browser window" (JavaScript-course remnant; it's the console) and "Step File:" for Step Five (inventory flag 17).

## After you finish
- [LifetimeSupply, FutureAge, TemperatureConversion](02-debrief-decision-making.md)
