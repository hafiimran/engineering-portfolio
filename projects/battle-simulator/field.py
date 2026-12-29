"""
ENG 1P13 Computing Assignment 4: p13kemon battle
Muhammad Hafi Imran

Purpose: makes the Field class which is a 5x5 grid that the player walks around to find opponents.
"""

import random

## Constants
NO_OPPONENT = -1         # value of an empty square, and of "nobody found"


## Class


class Field:
    """
    A 5x5 grid of squares that a player can explore.

    Instance variables (private):
        __grid: 2D list (5 rows of 5 columns). Each square holds NO_OPPONENT (-1) if empty, or the number of the opponent that is standing there.
        __row: the row of the player (0 is top row)
        __col: the column of the player (0 is left column)
    """

    def __init__(self):
        """
        Creates a field with the player in the middle square and three opponents with numbers 0,1 and 2 on three different random squares.
        Parameters: none
        Returns: none
        Outputs: none
        """
        self.__grid = []
        for r in range(5):
            row = []
            for c in range(5):
                row.append(NO_OPPONENT)
            self.__grid.append(row)

        self.__row = 2
        self.__col = 2
        # place each opponent on a random empty square
        number = 0
        while number < 3:
            r = random.randint(0, 4)
            c = random.randint(0, 4)
            # only place it if the square is empty and is not the middle square
            if self.__grid[r][c] == -1 and (r != self.__row or c != self.__col):
                self.__grid[r][c] = number
                number += 1

    def move(self, direction):
        """
        Moves the player one square.

        Parameters:
        direction: "u", "d", "l" or "r" (str)(uppercase and lowercase allowed)
        Returns: the number (0, 1 or 2) of the opponent on the new square, or NO_OPPONENT (-1) if its empty. A found opponent is removed from the field.
        Raises: ValueError if direction is not allowed or if the move would go off the edge
        Outputs: none
        """
        direction = direction.lower()
        new_row = self.__row
        new_col = self.__col

        if direction == "u":
            new_row = new_row - 1
        elif direction == "d":
            new_row = new_row + 1
        elif direction == "l":
            new_col = new_col - 1
        elif direction == "r":
            new_col = new_col + 1
        else:
            raise ValueError("Direction must be u, d, l or r.")

        if new_row < 0 or new_row >= 5 or new_col < 0 or new_col >= 5:
            raise ValueError("You can't move off the edge of the field.")

        self.__row = new_row
        self.__col = new_col

        found = self.__grid[new_row][new_col]
        self.__grid[new_row][new_col] = NO_OPPONENT
        return found

    def __str__(self):
        """return a picture of the field (str) showing the player and the
        opponents still on it. No parameters or output."""
        symbols = ["🔥", "💧", "🌿"]     #picture of the opponents
        text = "+" + "----+" * 5 + "\n"
        for r in range(5):
            text = text + "|"
            for c in range(5):
                if r == self.__row and c == self.__col:
                    text = text + " 🧑 |"
                elif self.__grid[r][c] == NO_OPPONENT:
                    text = text + "    |"
                else:
                    text = text + " " + symbols[self.__grid[r][c]] + " |"
            text = text + "\n"
            text = text + "+" + "----+" * 5 + "\n"
        return text