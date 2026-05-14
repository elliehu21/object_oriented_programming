# OOP — Inheritance: Performers and Productions

A second object-oriented programming assignment that builds on a base `Performer` class to demonstrate **inheritance**, `super()`, method overriding, and runtime type checks with `isinstance()`.

## What this assignment covers

- Creating child classes that inherit from a parent
- Calling `super().__init__(...)` to reuse the parent's constructor
- Adding new attributes and methods to specialized subclasses
- **Overriding** methods so the same method name behaves differently in each subclass
- Using `isinstance()` to safely accept or reject objects by type

## The class hierarchy

```
Performer  (base — name, age, height)
 ├── StageActor       adds: specialty, shows[]          methods: add_show, get_resume
 ├── VoiceActor       adds: voice_range, characters{}   methods: add_character, get_characters
 └── MusicalPerformer adds: instrument, repertoire[]    methods: add_song, get_repertoire
                     overrides: introduce()
```

Each subclass also overrides `__str__` so printing the object includes its specialized fields.

The `Production` class composes a mixed cast of any `Performer` subtype:

- `add_cast_member(performer)` uses `isinstance()` to reject non-performers with a warning.
- `get_cast_by_type(performer_type)` filters the cast by class (e.g. only `StageActor`s) using a list comprehension.
- `show_cast()` prints every member using their overridden `__str__`.

## How to run

```bash
python assignment.py
```

The `if __name__ == "__main__":` block creates one of each performer type, adds shows/characters/songs, prints them, calls `introduce()` on each (note how `MusicalPerformer` produces a different greeting), assembles them into a `Production`, demonstrates filtering by subclass, and verifies that adding a non-`Performer` (a plain string) is rejected with a warning.

## Notes

The assignment description lives in [`ASSIGNMENT.md`](ASSIGNMENT.md). The `Performer` base class is provided as starter code; the four subclasses (`StageActor`, `VoiceActor`, `MusicalPerformer`, `Production`) are the student's work.

No external dependencies — pure standard-library Python 3.