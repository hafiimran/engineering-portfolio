"""
ENG 1P13 Computing Assignment 4: p13kemon battle
Muhammad Hafi Imran

Purpose: the main program. It talks to the user and calls methods from the p13kemon and field classes.
"""
import random
from p13kemon import P13kemon
from field import Field

## Constants
OPPONENT_NAMES = ["Yilinchu", "Lilasaur", "Aaryander"]


## Functions

def create_player():
    """
    Ask the user for a name and attack stat until they are valid.

    Parameters: none
    Returns: the player's P13kemon
    Outputs: the prompts to the user and an error message for each bad entry
    """
    while True:
        try:
            name = input("What is your P13kemon's name? ")
            attack = int(input("What's your P13kemon's attack stat? (50 - 200) "))
            return P13kemon(name, attack, 100)
        except ValueError as error:
            print("Problem:", error)
            print("Let's try again.")


def create_opponents():
    """
    makes the opponents with random stats.

    Parameters: none
    Returns: a list of three P13kemon (index = opponent number)
    Outputs: none
    """
    opponents = []
    for name in OPPONENT_NAMES:
        # one opponent per name, with random attack (50-200) and hp (80-129)
        opponents.append(P13kemon(name, random.randint(50, 200), random.randint(80, 129)))
    return opponents


def fight(player, opponent):
    """
    fight until the opponent or the player is at 0 hp.

    Parameters:
    player: the player's P13kemon
    opponent: the opponent P13kemon being fought
    Returns: True if the opponent was captured or False if the player passed out
    Outputs: the stats and moves of every round, and the result
    """
    print()
    print("FIGHT!!! It's " + player.get_name() + " vs " + opponent.get_name() + ".")
    print(player)
    print(opponent)

    while player.get_hp() > 0 and opponent.get_hp() > 0:
        print()
        choice = input(player.get_name() + ": a)ttack, h)eal, e)nhance? ").lower()

        # player's move
        try:
            if choice == "a":
                print("  " + player.get_name() + " Attacks")
                player.attack(opponent)
            elif choice == "h":
                print("  " + player.get_name() + " Heals")
                player.heal()
            elif choice == "e":
                print("  " + player.get_name() + " Enhances")
                player.enhance()
            else:
                print("Please type a, h or e.")
                continue
        except ValueError as error:
            print("Problem:", error)

        # opponent's move, only if it is still standing
        if opponent.get_hp() > 0:
            number = random.randint(1, 3)
            try:
                if number == 1:
                    print("  " + opponent.get_name() + " Attacks")
                    opponent.attack(player)
                elif number == 2:
                    print("  " + opponent.get_name() + " Heals")
                    opponent.heal()
                else:
                    print("  " + opponent.get_name() + " Enhances")
                    opponent.enhance()
            except ValueError as error:
                print("Problem:", error)

        print(player)
        print(opponent)

    print()
    print("FIGHT IS OVER")
    if opponent.get_hp() == 0:
        print("*** " + opponent.get_name() + " Captured!!!")
        player.reset()
        return True
    print("*** " + player.get_name() + " Passed Out!")
    return False


def main():
    """
    runs the whole game.

    Parameters: none
    Returns: nothing
    Outputs: the field, stats, prompts and results
    """
    player = create_player()
    opponents = create_opponents()
    field = Field()
    captured = 0
    passed_out = False

    while captured < len(opponents) and not passed_out:
        print()
        print(field)
        print(player)
        for opponent in opponents:
            print(opponent)

        direction = input("(u)p, (d)own, (l)eft, or (r)ight? ")
        try:
            found = field.move(direction)
        except ValueError as error:
            print("Problem:", error)
            continue

        if found != -1:
            if fight(player, opponents[found]):
                captured += 1
            else:
                passed_out = True

    print()
    if passed_out:
        print("GAME OVER. You only captured " + str(captured) + " P13kemon.")
    else:
        print("YOU WIN! You captured all " + str(captured) + " P13kemon!")


main()