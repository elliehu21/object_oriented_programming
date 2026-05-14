# ============================================================
# OOP Assignment: Actors and Plays
# Read ASSIGNMENT.md before starting!
# ============================================================


# ------------------------------------------------------------
# PART 1 - Actor Class
# ------------------------------------------------------------

class Actor:
    """
    Represents a single actor with a name, age, and height.
    """

    def __init__(self, name, age, height):
        """
        Initialize an Actor.

        Parameters:
            name   (str)   : The actor's full name
            age    (int)   : The actor's age in years
            height (float) : The actor's height in inches
        """
        # Store each parameter as an instance attribute.
        # Hint: self.name = name
        self.name=name
        self.age=age
        self.height=height

    # --- Getters ---
    # A getter simply returns the value of a private attribute.
    # Example:
    #   def get_name(self):
    #       return self.name

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def get_height(self):
        return self.height

    # --- Setters ---
    # A setter updates an attribute after validating the new value.
    # Remember: age cannot be negative, height must be above 0.

    def set_name(self, new_name):
        self.name=new_name

    def set_age(self, new_age):
        """
        Update the actor's age.
        Print a warning and do NOT update if new_age is negative.
        """
        if new_age>=0:
            self.age=new_age
        else:
            print("Age cannot be less than 0")

    def set_height(self, new_height):
        """
        Update the actor's height.
        Print a warning and do NOT update if new_height is 0 or below.
        """
        if new_height>0:
            self.height=new_height
        else:
            print("Height must be greater than 0")

    def __str__(self):
        """
        Return a readable string describing the actor.
        Expected format: "Actor: Viola Davis | Age: 58 | Height: 63.0 in"
        """
        return f"Actor: {self.name} | Age: {self.age} | Height: {self.height} in"


# ------------------------------------------------------------
# PART 2 - Play Class
# ------------------------------------------------------------

class Play:
    """
    Represents a theatrical play with a title, lead actor,
    runtime in minutes, and the year it premiered.
    """

    def __init__(self, title, lead_actor, length_min, year):
        """
        Initialize a Play.

        Parameters:
            title      (str)   : The title of the play
            lead_actor (Actor) : An Actor object
            length_min (int)   : Runtime in minutes
            year       (int)   : Year premiered or written
        """
        self.title=title
        self.lead_actor=lead_actor
        self.length_min=length_min
        self.year=year

    # --- Getters ---

    def get_title(self):
        return self.title

    def get_lead_actor(self):
        return self.lead_actor

    def get_length_min(self):
        return self.length_min

    def get_year(self):
        return self.year

    # --- Setters ---

    def set_title(self, new_title):
        self.title=new_title

    def set_lead_actor(self, new_actor):
        self.lead_actor=new_actor

    def set_length_min(self, new_length):
        """
        Update the runtime.
        Print a warning and do NOT update if new_length is 0 or below.
        """
        if new_length<=0:
            print("Length must be greater than 0")
        else:
            self.length_min=new_length

    def set_year(self, new_year):
        """
        Update the year.
        Print a warning and do NOT update if new_year is before 1400.
        """
        if new_year<=1400:
            print("Year must be after 1400")
        else:
            self.year=new_year

    def __str__(self):
        """
        Return a multi-line summary of the play including lead actor info.

        Expected format:
            Play: Fences
            Lead Actor: Viola Davis | Age: 58 | Height: 63.0 in
            Length: 150 minutes
            Year: 1985
        """
        return (    
            f"Play: {self.title} \n" 
            f"Lead Actor: {self.lead_actor} \n"
            f"Length: {self.length_min} minutes \n" 
            f"Year: {self.year}"
        )


# ------------------------------------------------------------
# PART 3 - Main Block
# ------------------------------------------------------------
# This block only runs when you execute this file directly.
# It will NOT run if another file imports this one.

if __name__ == "__main__":

    # Step 1: Create two Actor objects
    actor1 = Actor("Tom Holland", 29, 68.0)
    actor2 = Actor("Tom Cruise", 63, 67.0)

    # Step 2: Create two Play objects using your actors
    play1 = Play("Spiderman", actor1, 133, 2017)
    play2 = Play("Top Gun", actor2, 110, 1986)

    # Step 3: Print both plays
    print(play1)
    print()
    print(play2)
    print()

    # Step 4: Update one actor's age using a setter, then print the play again
    actor1.set_age(30)
    print(play1)

    # Step 5: Try an invalid value and confirm the warning prints
    actor1.set_age(-5)