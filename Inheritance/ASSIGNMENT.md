# OOP Assignment 2: Inheritance — Performers and Productions

## Overview

In this assignment, you will build on the `Actor` class from Assignment 1 to learn **inheritance** — one of the most powerful ideas in OOP. You will create specialized types of performers that share a common foundation but add their own unique abilities.

By the end of this lesson, you will understand:

- What inheritance is and why it's useful
- How to create a **child class** that extends a **parent class**
- How to use `super()` to call the parent's `__init__`
- How to **override** methods to change behavior in a child class
- How to use `isinstance()` to check an object's type

---

## Background: What is Inheritance?

In the real world, categories have subcategories. A **performer** is a general concept — but a **stage actor**, a **voice actor**, and a **musical performer** are all specific *kinds* of performers. They share common traits (name, age) but each has unique skills.

Inheritance lets us model this in code. Instead of copying and pasting the same attributes into three different classes, we write them once in a **parent class** and let **child classes** inherit them automatically.

```python
class Performer:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class StageActor(Performer):       # StageActor inherits from Performer
    def __init__(self, name, age, specialty):
        super().__init__(name, age)  # Calls Performer's __init__
        self.specialty = specialty   # Adds something new
```

Key vocabulary:

| Term              | Meaning                                                     |
|-------------------|-------------------------------------------------------------|
| **Parent class**  | The general class being inherited from (also: base class)   |
| **Child class**   | The specialized class that inherits (also: subclass)        |
| `super()`         | A function that lets you call the parent class's methods    |
| **Override**      | When a child class redefines a method from the parent       |

---

## Starter Code

Your starting point is a `Performer` base class. This is a simplified, cleaned-up version of your `Actor` class from Assignment 1. **It is already complete — do not modify it.**

Open `assignment.py` and read through the `Performer` class before continuing.

---

## Part 1 — StageActor (Basic Inheritance)

Create a `StageActor` class that **inherits from** `Performer`.

A stage actor is a performer who also has a `specialty` (e.g., "drama", "comedy", "improv") and tracks which **shows** they have appeared in as a list.

### Requirements

- `StageActor` should inherit from `Performer`.
- Its `__init__` should accept `name`, `age`, `height`, and `specialty`.
  - Use `super().__init__(...)` to handle `name`, `age`, and `height`.
  - Set `self.specialty` and initialize `self.shows` as an empty list.
- Add a method `add_show(show_title)` that appends a show title string to `self.shows`.
- Add a method `get_resume()` that returns a formatted string listing the actor's shows (see example below). If no shows, return `"No shows yet."`
- **Override** the `__str__` method so it includes the specialty. Use `super().__str__()` to get the base string and add to it.

### Example Output

```
StageActor: Viola Davis | Age: 58 | Height: 63.0 in | Specialty: drama

Resume:
  1. Fences
  2. King Hedley II
```

---

## Part 2 — VoiceActor (More Inheritance Practice)

Create a `VoiceActor` class that also **inherits from** `Performer`.

A voice actor has a `voice_range` (e.g., "soprano", "baritone", "versatile") and can track the **characters** they've voiced as a dictionary mapping character names to project names.

### Requirements

- `VoiceActor` should inherit from `Performer`.
- Its `__init__` should accept `name`, `age`, `height`, and `voice_range`.
  - Use `super().__init__(...)` to handle the shared attributes.
  - Set `self.voice_range` and initialize `self.characters` as an empty dictionary `{}`.
- Add a method `add_character(character_name, project_name)` that stores the character in `self.characters`.
- Add a method `get_characters()` that returns a formatted string listing all characters and their projects. If none, return `"No characters yet."`
- **Override** `__str__` to include the voice range.

### Example Output

```
VoiceActor: Cree Summer | Age: 55 | Height: 65.0 in | Voice Range: versatile

Characters:
  - Elmyra Duff (Tiny Toon Adventures)
  - Susie Carmichael (Rugrats)
```

---

## Part 3 — MusicalPerformer (Inheritance + Override)

Create a `MusicalPerformer` class that inherits from `Performer`.

A musical performer has an `instrument` they play and tracks their **repertoire** — a list of song titles they can perform.

### Requirements

- `MusicalPerformer` should inherit from `Performer`.
- Its `__init__` should accept `name`, `age`, `height`, and `instrument`.
- Add a method `add_song(song_title)` to append to the repertoire list.
- Add a method `get_repertoire()` that returns a formatted string of all songs, or `"No songs yet."`
- **Override** the `introduce()` method from `Performer`. Instead of the default introduction, it should return:
  `"Hi, I'm {name} and I play {instrument}."`

### Example Output

```
MusicalPerformer: Lin-Manuel Miranda | Age: 46 | Height: 70.0 in | Instrument: piano

Hi, I'm Lin-Manuel Miranda and I play piano.

Repertoire:
  1. My Shot
  2. Wait For It
```

---

## Part 4 — The Production Class (Composition + isinstance)

Create a `Production` class that represents a show with a mixed cast. This is similar to your `Play` class from Assignment 1, but now the cast can include **any type of Performer**.

### Requirements

- `__init__` should accept `title` and `year`. Initialize `self.cast` as an empty list.
- Add a method `add_cast_member(performer)` that only adds the performer if they are an instance of `Performer` (use `isinstance()`). If not, print a warning.
- Add a method `get_cast_by_type(performer_type)` that returns a list of cast members matching the given type. For example, `get_cast_by_type(VoiceActor)` returns only voice actors.
- Add a method `show_cast()` that prints every cast member using their `__str__`.
- Write a `__str__` method that returns the production title, year, and total cast size.

### Example Usage

```python
show = Production("Into the Woods", 2022)
show.add_cast_member(some_stage_actor)
show.add_cast_member(some_musical_performer)
show.add_cast_member("not a performer")  # Should print warning

stage_actors = show.get_cast_by_type(StageActor)
```

---

## Part 5 — Putting It All Together

In the `if __name__ == "__main__":` block:

1. Create at least **one of each** performer type (StageActor, VoiceActor, MusicalPerformer).
2. Add shows/characters/songs to each performer using their respective methods.
3. Print each performer to see their `__str__` output.
4. Call the `introduce()` method on each — notice how MusicalPerformer's version is different!
5. Create a `Production` and add all your performers to it.
6. Use `get_cast_by_type()` to filter and print only one type.
7. Try adding a plain string to the cast — confirm you get a warning.

---

## Stretch Goals (Optional)

If you finish early, try one or more of these:

- Create a `Dancer` class that inherits from `Performer` with a `dance_style` attribute and a list of `performances`.
- Make `MusicalPerformer` inherit from **both** `Performer` and add a second parent (research "multiple inheritance" in Python).
- Add a method to `Production` called `full_program()` that prints a nicely formatted playbill showing the production info and each cast member's details and resume/characters/repertoire.