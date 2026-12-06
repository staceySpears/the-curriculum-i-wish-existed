---
repo: ata-week-14
activity: StacksAndQueues/Playlist
concepts: [C77, C78, C79, C80, C81, C15, C16, C56, C69, C70, C57, C31, C97, C39]
gap_types: [Conceptual bridge, Procedural, Contextual, Environment]
status: draft
---

# Debrief — StacksAndQueues/Playlist
**Source:** ata-week-14 / StacksAndQueues/Playlist · **Tags:** [ADDED] (quotes marked [ACTIVITY]) · **Module:** [09](00-module.md)

## What you built
A `Playlist` wrapping `Queue<Song>`: `addSong` → `add`, `getNextSong` → `remove`, or `null` when empty.

## Why it was designed this way
[ADDED] The smallest FIFO you can build. The design question is what to return when it's empty, and the app asks it
directly ("What happens if the queue is empty?").

## What to notice
- `Queue` has two method families: `add`/`remove`/`element` throw when they can't proceed; `offer`/`poll`/`peek` return
  `false`/`null`. The learner guarded `remove()` with `isEmpty()`. `poll()` does the same in one call.
- `Song` is a `final` class with `final` fields, so it's immutable and safe to share.

## Where people get stuck
- Declaring the field as `LinkedList<Song>` instead of `Queue<Song>`, which exposes list methods that break FIFO.

## Flags in the source
- Stale `// TODO: implement this` comments above finished code.

## Connects forward
Queues drive BFS in module 10 and the `ConcurrentLinkedQueue` in P4 (module 15).
