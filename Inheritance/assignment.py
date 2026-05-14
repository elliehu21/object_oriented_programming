# ============================================================
# OOP Assignment 2: Inheritance — Performers and Productions
# ============================================================
# Build on what you learned in Assignment 1 (Actor & Play)
# by creating specialized performer types using INHERITANCE.
# ============================================================


# ------------------------------------------------------------
# PERFORMER BASE CLASS (Complete — do not modify)
# ------------------------------------------------------------

class Performer:
    """
    Base class for all types of performers.
    This is a cleaned-up version of your Actor class from Assignment 1.
    """

    def __init__(self, name, age, height):
        self.name = name
        self.age = age
        self.height = height

    # --- Getters ---

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def get_height(self):
        return self.height

    # --- Setters (with validation) ---

    def set_name(self, new_name):
        self.name = new_name

    def set_age(self, new_age):
        if new_age < 0:
            print(f"Warning: age cannot be negative. '{new_age}' was rejected.")
        else:
            self.age = new_age

    def set_height(self, new_height):
        if new_height <= 0:
            print(f"Warning: height must be greater than 0. '{new_height}' was rejected.")
        else:
            self.height = new_height

    def introduce(self):
        """Default introduction for any performer."""
        return f"Hi, I'm {self.name} and I'm a performer."

    def __str__(self):
        return f"Performer: {self.name} | Age: {self.age} | Height: {self.height} in"


# ------------------------------------------------------------
# PART 1 — StageActor (inherits from Performer)
# ------------------------------------------------------------

# TODO: Create the StageActor class
#
# - Inherit from Performer
# - __init__ should accept: name, age, height, specialty
#   - Call super().__init__() with name, age, height
#   - Set self.specialty
#   - Initialize self.shows as an empty list
class StageActor(Performer):
    def __init__(self, name, age, height, specialty):
        super().__init__(name, age, height)
        self.specialty=specialty
        self.shows=[]

# - Add method: add_show(title)
#   - Appends the show title to self.shows
    def add_show(self, title):
        self.shows.append(title)
# - Add method: get_resume()
#   - Returns a formatted string listing all shows (numbered)
#   - If no shows, return "No shows yet."
#   - Example:
#       Resume:
#         1. Fences
#         2. King Hedley II
    def get_resume(self):
        if not self.shows:
            return ("No shows yet")
        lines=["Resume"]
        for i, show in enumerate(self.shows, 1):
            lines.append(f"{i}. {show}")
        return "\n".join(lines)

#
# - Override __str__ to show:
#   "StageActor: Viola Davis | Age: 58 | Height: 63.0 in | Specialty: drama"
#   HINT: Use super().__str__() and replace "Performer" with "StageActor",
#         then add the specialty info.
    def __str__(self):
        base = super().__str__().replace("Performer", "StageActor")
        # if we were to call the superclass __str__, it would return "Performer: ...", so we replace that with "StageActor: ..."
        return f"{base} | Specialty: {self.specialty}"

# ------------------------------------------------------------
# PART 2 — VoiceActor (inherits from Performer)
# ------------------------------------------------------------

# TODO: Create the VoiceActor class
#
# - Inherit from Performer
# - __init__ should accept: name, age, height, voice_range
#   - Call super().__init__() with name, age, height
#   - Set self.voice_range
#   - Initialize self.characters as an empty dictionary {}
class VoiceActor(Performer):
    def __init__(self, name, age, height, voice_range):
        super().__init__(name, age, height)
        self.voice_range=voice_range
        self.characters={}
# - Add method: add_character(character_name, project_name)
#   - Stores character_name as key, project_name as value
    def add_character(self, character_name, project_name):
        self.characters[character_name]=project_name
# - Add method: get_characters()
#   - Returns a formatted string listing all characters
#   - If none, return "No characters yet."
#   - Example:
#       Characters:
#         - Elmyra Duff (Tiny Toon Adventures)
#         - Susie Carmichael (Rugrats)
    def get_characters(self):
        if not self.characters:
            return ("No characters yet.")
        lines = ["Characters: "]
        for char, project in self.characters.items():
            lines.append(f"  - {char} ({project})")
        return "\n".join(lines)
# - Override __str__ to include voice_range
    def __str__(self):
        base=super().__str__().replace("Performer", "VoiceActor")
        return f"{base} | Voice Range: {self.voice_range}"

# ------------------------------------------------------------
# PART 3 — MusicalPerformer (inherits from Performer)
# ------------------------------------------------------------

# TODO: Create the MusicalPerformer class
#
# - Inherit from Performer
# - __init__ should accept: name, age, height, instrument
#   - Call super().__init__() with name, age, height
#   - Set self.instrument
#   - Initialize self.repertoire as an empty list
class MusicalPerformer(Performer):
    def __init__(self, name, age, height, instrument):
        super().__init__(name, age, height)
        self.instrument=instrument
        self.repertoire=[]
# - Add method: add_song(song_title)
#   - Appends a song title to self.repertoire
    def add_song(self, song_title):
        self.repertoire.append(song_title)
# - Add method: get_repertoire()
#   - Returns a formatted string listing all songs (numbered)
#   - If none, return "No songs yet."
    def get_repertoire(self):
        if not self.repertoire:
            return "No songs yet."
        lines=["Repertoire:"]
        for i, song in enumerate(self.repertoire, 1):
            lines.append(f"{i}. {song}")
        return "\n".join(lines)
# - OVERRIDE introduce():
#   - Instead of the default, return:
#     "Hi, I'm {name} and I play {instrument}."
#   - This is the key learning moment — the SAME method name
#     behaves DIFFERENTLY in the child class!
#
# - Override __str__ to include instrument
    def introduce(self):
        return f"Hi, I'm {self.name} and I play {self.instrument}."
    def __str__(self):
        base= super().__str__().replace("Performer", "MusicalPerformer")
        return f"{base} | Instrument: {self.instrument}"
# ------------------------------------------------------------
# PART 4 — Production (uses isinstance)
# ------------------------------------------------------------

# TODO: Create the Production class
class Production ():
# - __init__ should accept: title, year
#   - Initialize self.cast as an empty list
    def __init__(self, title, year):
        self.title=title
        self.year=year
        self.cast=[]
# - Add method: add_cast_member(performer)
#   - Use isinstance(performer, Performer) to check the type
#   - If valid, append to self.cast
#   - If not, print: "Warning: {performer} is not a Performer."
    def add_cast_member(self, performer):
        if isinstance(performer, Performer):
            self.cast.append(performer)
        else:
            print(f"Warning: {performer} is not a Performer.")
# - Add method: get_cast_by_type(performer_type)
#   - Returns a list of cast members that match the given type
#   - Example: get_cast_by_type(StageActor) → only StageActors
#   - HINT: Use isinstance() in a loop or list comprehension
    def get_cast_by_type(self, performer_type):
        return [p for p in self.cast if isinstance(p, performer_type)]
# - Add method: show_cast()
#   - Prints each cast member using print()
    def show_cast(self):
        if not self.cast:
            print("No cast members yet.")
        else:
            for p in self.cast:
                print(p)

# - __str__ should return:
#   "Production: {title} ({year}) — Cast: {number} performers"
    def __str__(self):
        return f"Production: {self.title} ({self.year}) - Cast: {len(self.cast)} performers"


# ------------------------------------------------------------
# PART 5 — Putting It All Together
# ------------------------------------------------------------

if __name__ == "__main__":

    # TODO Step 1: Create one of each performer type
    # Example:
    stage1 = StageActor("Viola Davis", 58, 63.0, "drama")
    voice1 = VoiceActor("Cree Summer", 55, 65.0, "versatile")
    music1 = MusicalPerformer("Lin-Manuel Miranda", 46, 70.0, "piano")

    # TODO Step 2: Add shows/characters/songs to each performer
    # Example:
    stage1.add_show("Fences")
    voice1.add_character("Elmyra Duff", "Tiny Toon Adventures")
    music1.add_song("My Shot")

    # TODO Step 3: Print each performer (tests your __str__ overrides)
    print(stage1)
    print(voice1) 
    print(music1)
    # TODO Step 4: Call introduce() on each performer
    # Notice how MusicalPerformer gives a DIFFERENT response!
    print(stage1.introduce())
    print(voice1.introduce())
    print(music1.introduce())

    # TODO Step 5: Create a Production and add all performers
    # Example:
    show = Production("Variety Showcase", 2025)
    show.add_cast_member(stage1)
    show.add_cast_member(voice1)
    show.add_cast_member(music1)
    print()
    print(show)
    print()

    # TODO Step 6: Use get_cast_by_type() to filter the cast
    for p in show.get_cast_by_type(StageActor):
        print(f" {p.get_name()}")
    print()
    # TODO Step 7: Try adding a non-Performer (e.g., a string)
    #   show.add_cast_member("Not a real performer")
    print("Attempting to add a non-Performer to the cast:")
    show.add_cast_member("Not a real performer")