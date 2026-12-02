def main():
    '''BASE FRAMEWORK'''
    ##Start on main menu

    #Select a difficulty:
        #easy
        #medium
        #hard

    #Board setup

    #board display

    #either Game Won -> Exit
    #or Game Lost -> Retry
    pass
    print("End of program")

if __name__ == "__main__":
    main()

'''
Once the player has chosen a difficulty, a partially filled Sudoku board is shown. There are a few operations the user can use to interact with the game:

The user can select a cell by clicking on it. Please note that the user can select any cell; however, the user can only edit the cells that are not randomly generated.

Once a cell is selected, the user can type a single-digit number to ‘sketch’ it in the cell (see the game-in-progress screenshot for an example).

If the selected cell has a sketched value, the user can press the return (enter) key to submit their guess.

The user can select a different cell by clicking on it, or by using the arrow keys.

If the board is full and solved completely correctly, the game win screen is displayed. If the board is full but not solved correctly, the game over screen should be displayed.

During the game, there are three buttons below the board:

The Reset button will reset the board to its initial state.

The Restart button will take the user back to the Game Start screen.

The Exit button will end the program.

'''
