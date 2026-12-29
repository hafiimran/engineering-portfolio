"""
ENG 1P13 Computing Assignment 4: p13kemon battle
Muhammad Hafi Imran

Purpose: makes the P13kemon class that stores the stats of a P13kemon and lets it attack, heal, and enhance.
"""

## Constants
STAT_TOTAL = 250         # attack+defense always add up to this


## Class
class P13kemon:
    """
    A P13kemon with a name, attack, defense, and hp.

    Instance variables (private):
        __name: name of the P13kemon (str)
        __attack: current attack stat (int)
        __defense: defense stat, always STAT_TOTAL-original attack (int)
        __hp: current health (int)
        __original_attack: the attack stat when it was created (int)
        __original_hp: the hp stat when it was created (int)
        """

    def __init__(self, name, attack, hp):
        """
        Creates a P13kemon.

        Parameters:
        name: the name of the P13kemon (str)
        attack: the starting attack stat (int)
        hp: the starting health (int)
        Returns: nothing
        Raises: ValueError if name is empty, attack is out of range or hp is not above 0
        Outputs: none
        """
        if name == "":
            raise ValueError("The name cannot be empty.")
        if attack < 50 or attack > 200:
            raise ValueError("Attack must be between 50 and 200.")
        if hp <= 0:
            raise ValueError("HP must be greater than 0.")

        self.__name = name
        self.__attack = attack
        self.__defense = STAT_TOTAL - attack
        self.__hp = hp
        self.__original_attack = attack
        self.__original_hp = hp

    ## Get methods
    def get_name(self):
        """Return the name of this P13kemon (str). No parameters or output."""
        return self.__name

    def get_attack(self):
        """Return the current attack stat (int). No parameters or output."""
        return self.__attack

    def get_defense(self):
        """Return the defense stat (int). No parameters or output."""
        return self.__defense

    def get_hp(self):
        """Return the current hp (int). No parameters or output"""
        return self.__hp

    ## Actions
    def attack(self, opponent):
        """Attack another P13kemon which decreases its hp.

        Parameters:
        opponent: the P13kemon being attacked
        Returns: the damage done (int)
        Raises: ValueError if this P13kemon has no hp left
        Outputs: none
        """
        if self.__hp <= 0:
            raise ValueError(self.__name + " has passed out and cannot attack.")

        # damage = 25 * attack / opponent's defense, rounded down
        damage = int(25 * self.__attack / opponent.get_defense())
        if damage > opponent.__hp:      # hp can never drop below 0
            damage = opponent.__hp
        opponent.__hp = opponent.__hp - damage
        return damage

    def heal(self):
        """
        add 30 to hp, but never go above the original hp.

        Parameters: none
        Returns: the hp gained (int)
        Raises: ValueError if this P13kemon has no hp left
        Outputs: none
        """
        if self.__hp <= 0:
            raise ValueError(self.__name + " has passed out and cannot heal.")

        gained = 30 # a heal adds 30 hp
        if self.__hp + gained > self.__original_hp:
            gained = self.__original_hp - self.__hp
        self.__hp = self.__hp + gained
        return gained

    def enhance(self):
        """
        Multiplies the attack stat by 1.5 (rounded to an int).

        Parameters: none
        Returns: the new attack stat (int)
        Outputs: none
        """
        self.__attack = round(self.__attack * 1.5)
        return self.__attack

    def reset(self):
        """
        Put hp and attack back to the values they had when created.

        Parameters: none
        Returns: none
        Outputs: none
        """
        self.__hp = self.__original_hp
        self.__attack = self.__original_attack

    def __str__(self):
        """
        Return a one-line report of the name and current stats (str).
        No parameters or output.
        """
        return (self.__name + ": Attack=" + str(self.__attack)
                + ", Defense=" + str(self.__defense)
                + ", HP=" + str(self.__hp) + ".")