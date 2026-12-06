---
repo: all
activity: F01 (first commit); every activity
concepts: [C14, C13]
gap_types: [Definitional, Procedural, Contextual, Debugging]
status: draft
---

# Git, GitHub Classroom, and Checkstyle
**Source:** every repo ("Commit the changes to Main.java to turn in") · **Tags:** [ADDED] · **Gap type:** Definitional, Procedural, Contextual, Debugging

## The problem it solves
Code changes. Without a record you can't undo a bad change, see what you changed, or hand your work to someone else
safely. Teams also need a shared copy everyone pushes to. Git keeps the record. GitHub hosts the shared copy.
**GitHub Classroom** is how the boot camp gave each learner their own copy of each assignment. That is why every repo
ends in `-staceySpears`.

**Checkstyle** solves a different problem: in a team, style arguments waste review time. A tool that enforces one style
mechanically ends the argument.

## Definition
- **Repository (repo):** a project folder plus its full history (`.git/`).
- **Commit:** a saved snapshot with a message. **Stage** (`git add`) chooses what goes into the next commit.
- **Remote:** a copy elsewhere, usually `origin` on GitHub. **Push** sends commits there. **Pull** brings others'
  commits back.
- **Branch:** a movable name for a line of commits. `main` (older repos: `master`) is the default.
- **GitHub Classroom:** an assignment link that creates a private repo per learner from a template repo.
- **Checkstyle:** a build step that fails when code breaks style rules (line length, naming, Javadoc, unused imports).
  In ATA it is configured in `Utilities/ATACheckstyle`.

## Mental model
Three places your code can be: **working folder** (what you're editing) → `git add` → **staging area** (what the next
commit will contain) → `git commit` → **local history** → `git push` → **GitHub**. `git status` tells you which of these
each file is in.

## Minimal example
```
$ git status                       # what changed?
$ git diff                         # exactly what changed?
$ git add src/Main.java            # stage one file
$ git commit -m "Solve katas 1-4"  # snapshot with a reason
$ git push                         # publish (this is "turning it in")
$ git log --oneline -5             # recent history
$ git restore src/Main.java        # throw away uncommitted edits to one file
```

## When to use it
- Commit whenever something works, even if it's not finished. Small commits are cheap undo points.
- Write messages that say *why* or *what*, not "update".
- Run the build (which runs Checkstyle) before you push, so the failure shows up on your machine and not in CI.

## When NOT to use it / alternatives
- Don't commit build output (`build/`, `out/`, `.class`), IDE settings, or secrets (AWS keys). That's what
  `.gitignore` is for.
- Don't use `git push --force` on a shared branch. It rewrites what teammates already pulled.
- A Checkstyle rule you disagree with is fixed by changing the shared config with team agreement, not by
  suppressing it file by file.

## Common mistakes
- Editing on GitHub and locally at the same time. Your next push is rejected because the histories diverged. Fix:
  `git pull`, resolve, push.
- Committing `out/` folders. [ACTIVITY] F09 and F12 actually contain committed `out/` directories, which is build
  output that shouldn't be in the repo.
- Treating a Checkstyle failure as a code bug. Read the message: it names the rule and the line.

## How it shows up in this boot camp
- [ACTIVITY] Intro READMEs: "Commit the changes to Main.java to turn in." Your push *was* your submission.
- [ACTIVITY] Repos are Classroom copies (`<assignment>-staceySpears`). The two team repos (LBC, capstone) are owned by
  teammates (Module 16, 21). There you shared one remote and needed branches + pull requests.
- [ACTIVITY] ATA repos run Checkstyle from `Utilities/ATACheckstyle` as part of the Gradle build.

## Check yourself
1. You edited three files but want to commit only one. Which command makes that possible?
2. `git push` is rejected with "Updates were rejected because the remote contains work that you do not have locally."
   What happened and what do you run?
3. Why does a team adopt Checkstyle instead of agreeing on style in code review?
4. Name two kinds of files that should be in `.gitignore`.

<details><summary>Answers</summary>

1. `git add <that-file>`, then `git commit`. Staging is the selection step.
2. Someone (maybe you, on another machine or on GitHub) pushed commits you don't have. `git pull`, resolve any
   conflicts, then `git push`.
3. A mechanical check is consistent, fast, and impersonal, so review time goes to logic instead of formatting.
4. Any two of: build output (`build/`, `out/`, `*.class`), IDE files (`.idea/`, `*.iml` if not shared), local config
   (`local.properties`), secrets.
</details>
