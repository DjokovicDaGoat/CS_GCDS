import random
import time

"""
Name: Joaquin Urrutia
Description: tic tace toe game for 3x3 and 5x5(s)
Bugs: None known
Date: 9/27/2026
Bonuses: Board size selection, score tracker, colored text
Log: Initial version: 10/10/2026
     10/27/2026 Updated to include a menu and character search functionality
"""
def color_text(text, color_name):
    '''
    Ms. Marciano Code given last year
    '''   
    colors = {
        'black': '\033[30m',
        'red': '\033[31m',
        'green': '\033[32m',
        'yellow': '\033[33m',
        'blue': '\033[34m',
        'magenta': '\033[35m',
        'cyan': '\033[36m',
        'white': '\033[37m',
        'reset': '\033[0m',
    }

    color_code = colors.get(color_name.lower(), '\033[37m')
    return f"{color_code}{text}\033[0m"


def print_colored_text(text, color):
    '''
    Ms. Marciano Code given last year
    '''   
    print(color_text(text, color))


def input_colored_text(text, color):
    '''
    Ms. Marciano Code given last year
    '''
    return input(color_text(text, color))

def get_player_info():
    '''
    Gets the name of players and saves it

        Args:
            none

        Returns:
            the name of player1 and player2
    '''
    #gets both players username
    player1 = input("What is your name?: ")
    print(f"OK so you are {player1}")
    player2 = input("What is your name?: ")
    print(f"OK so your are {player2}")
    return player1, player2

def choose_board_size():
    '''
    Asks the users which board size they want to play.

        Args:
            none

        Returns:
            3 if the user chooses 3x3
            5 if the user chooses 5x5

    Repeats the question if the user enters an invalid answer.
    '''
    #Explains how the user picks the board size
    while True:
        choice = input_colored_text(
            "Choose board size (3x3 or 5x5): ", "cyan" ).lower().strip()

        if choice in ["3", "3x3"]:
            return 3
        elif choice in ["5", "5x5"]:
            return 5
        else:
            print("Please choose 3x3 or 5x5.")

def get_players_play_order(player1, player2):
    '''
    Randomly chooses a player to go first. Also asks the player who is going first what symbol (X, or O) and returns it

        Args:
            player1(string)
            player2(string)

        Returns:
            the order of player between player1 and player2
            the symbol for both players in accoradance to order
    '''
    #randomly chooses order
    first = random.choice([player1, player2])
    print("Choosing who is going first.")
    time.sleep(2)
    print("AND...")
    time.sleep(1)
    print("--------")
    print(first, "will go first.")
    time.sleep(1)
    symbol = input(first + ", do you want to be X or O?: ").upper()

    while symbol != "X" and symbol != "O":
        symbol = input("Choose X or O: ").upper()

    return first, symbol


def tic_tac_toe_board(board):
    '''
    Displays tic tac toe board with rown and clumn numbers to help user make their move

        Args:
            board(list)
        
        Returns:
            nothing
    '''
    #displays tic tac toe board
    print("    1   2    3")
    print("1", "|", board[0][0], "|", board[0][1], "|", board[0][2], "|")
    print("   -------------")
    print("2", "|", board[1][0], "|", board[1][1], "|", board[1][2], "|")
    print("   ------------")
    print("3", "|", board[2][0], "|", board[2][1], "|", board[2][2], "|")


def get_player_move(board, player):  
    '''
    Gets player move depending on the order of play taken from get get_players_play_order().

        Args:
            board(list)
            player(str)

    Returns:
            player moves
    '''  
    #Explains how a 3x3 move is entered and checked
    while True:  
        print("Now it's your turn, Player", player)  

        try:  
            row = int(input("Enter Row (1-3): ")) - 1                                   #Gets row 1-3 and subtracts 1 so it matches the list spot (0-2)
            column = int(input("Enter Column (1-3): ")) - 1                             #Gets column 1-3 and subtracts 1 so it matches the list spot (0-2)
        except ValueError:                                                              #Runs if the user did not type a number
            print("Please enter a valid number.")  
            continue  

        if row not in range(3) or column not in range(3):                               #Checks if the number is outside 1-3
            print("Please enter numbers between 1 and 3.")  
        elif board[row][column] == "-":                                                 #Checks if that spot is still empty
            board[row][column] = player                                                 #Puts X or O in that spot
            break  
        else: 
            print("That square is already taken. Try again.")  


def check_winner(board, player):
    '''
    Checks all the possible ways a player can win. This function is used every turn untill there actually is a winner
        Args:
            board(list)
            player(str)

    Returns: 
        the result dpending on which player won.
    '''
    #checks all possible win combinataions
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    elif board[0][0] == player and board[0][1] == player and board[0][2] == player:
        return True
    elif board[1][0] == player and board[1][1] == player and board[1][2] == player:
        return True
    elif board[2][0] == player and board[2][1] == player and board[2][2] == player:
        return True
    elif board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    elif board[0][1] == player and board[1][1] == player and board[2][1] == player:
        return True
    elif board[0][0] == player and board[1][0] == player and board[2][0] == player:
        return True
    elif board[0][2] == player and board[1][2] == player and board[2][2] == player:
        return True
    else:
        return False


def check_draw(board):
    '''
    checks if the board displays a draw, meaning no ones wins.

        Args:
            board(list)

        Returns:    
            if the board has a draw, meaning that no one one and that no points are added to the scoreboard function

    '''
    #checks if there is a draw
    return all("-" not in row for row in board)                   #all() goes through all condtions and sees if it is true


def display_scoreboard(player1, player1_score, player2, player2_score):
    '''
    Displays scoreboard of both players on total wins

        Args:
            player1(str)
            player1_score(int)
            player2(str)
            player2_score(int)

        Returns:  
            player1(str)
            player1_score(int)
            player2(str)
            player2_score(int)
    '''
    #shows scoreboard
    print("------ SCOREBOARD ------")
    print(f"{player1}: {player1_score}")
    print(f"{player2}: {player2_score}")
    print("------------------------")
    return player1, player1_score, player2, player2_score


def play_again():  
    '''
    Asks the users if they want to play again.

        Args:
            none
        
        Returns: 
           True if the users want to play again.
           False if the users want to quit.
    '''  
    #Explains how the play-again question works
    while True: 
        choice = input_colored_text("Would you like to play again? (yes/no): ", "cyan").lower().strip()  #Makes the answer lowercase and trims spaces

        if choice in ["yes", "y"]:                                                                       #Checks if the user said yes
            return True  
        elif choice in ["no", "n"]:                                                                      #Checks if the user said no
            print_colored_text("Thanks for playing Tic-Tac-Toe!", "green")  
            return False  
        else:  
            print("Please enter yes or no.")  



def five_by_five_tic_tac_toe_board(board_2):
    '''
    
    Displays the 5x5 Tic-Tac-Toe board with numbered rows and columns.

    Args:
        board_2 (list)

    Returns:
        nothing
    '''
    #displays 5x5 board
    print("    1   2   3   4   5")
    print("1", "|", board_2[0][0], "|", board_2[0][1], "|",  board_2[0][2], "|",board_2[0][3],"|", board_2[0][4], "|")
    print("   -------------------")
    print("2", "|", board_2[1][0], "|", board_2[1][1], "|", board_2[1][2], "|", board_2[1][3],"|", board_2[1][4], "|")
    print("   -------------------")
    print("3", "|", board_2[2][0], "|", board_2[2][1], "|", board_2[2][2], "|", board_2[2][3],"|", board_2[2][4], "|")
    print("   -------------------")
    print("4", "|", board_2[3][0], "|", board_2[3][1], "|", board_2[3][2], "|", board_2[3][3],"|", board_2[3][4], "|")
    print("   -------------------")
    print("5", "|", board_2[4][0], "|", board_2[4][1], "|", board_2[4][2], "|", board_2[4][3],"|", board_2[4][4], "|")


def get_player_move_5x5(board_2, player): 
    '''
    Gets the move of the first player for the 5x5.

        Args:
            board_2(list)
            player(str)

        Returns: 
            nothing
  
    '''  
    #Explains how a 5x5 move is entered and checked
    while True:  
        print("Now it's your turn, Player", player)                 #Shows whose turn it is (X or O)

        try:  
            row = int(input("Enter Row (1-5): ")) - 1               #Gets row 1-5 and subtracts 1 to match the list spot (0-4)
            column = int(input("Enter Column (1-5): ")) - 1         #Gets column 1-5 and subtracts 1 to match the list spot (0-4)
        except ValueError:                                          #Runs if the user did not type a number
            print("Please enter a valid number.")  
            continue 

        if row not in range(5) or column not in range(5):           #Checks if the number is outside 1-5
            print("Please enter numbers between 1 and 5.")  

        elif board_2[row][column] == "-":                           #Checks if that spot is still empty
            board_2[row][column] = player                           #Puts X or O in that spot
            break  
        else:  
            print("That square is already taken. Try again.")  


def check_winner_5x5(board_2, player):
    '''
    Has a list of all the possiibilies of a winner in a 5x5 board. Checks winner for 5x5 board specifically every move

        Args
            board_2(list)
            player(str)

    Returns:
    if a player makes a winning move, returns true
    if a player does not make a winning move, return false
    '''
    #goes through all possible win scenarios of 5x5 board
    if board_2[0][0] == player and board_2[0][1] == player and board_2[0][2] == player and board_2[0][3] == player and board_2[0][4] == player:
        return True
    elif board_2[1][0] == player and board_2[1][1] == player and board_2[1][2] == player and board_2[1][3] == player and board_2[1][4] == player:
        return True
    elif board_2[2][0] == player and board_2[2][1] == player and board_2[2][2] == player and board_2[2][3] == player and board_2[2][4] == player:
        return True
    elif board_2[3][0] == player and board_2[3][1] == player and board_2[3][2] == player and board_2[3][3] == player and board_2[3][4] == player:
        return True
    elif board_2[4][0] == player and board_2[4][1] == player and board_2[4][2] == player and board_2[4][3] == player and board_2[4][4] == player:
        return True

    elif board_2[0][0] == player and board_2[1][0] == player and board_2[2][0] == player and board_2[3][0] == player and board_2[4][0] == player:
        return True
    elif board_2[0][1] == player and board_2[1][1] == player and board_2[2][1] == player and board_2[3][1] == player and board_2[4][1] == player:
        return True
    elif board_2[0][2] == player and board_2[1][2] == player and board_2[2][2] == player and board_2[3][2] == player and board_2[4][2] == player:
        return True
    elif board_2[0][3] == player and board_2[1][3] == player and board_2[2][3] == player and board_2[3][3] == player and board_2[4][3] == player:
        return True
    elif board_2[0][4] == player and board_2[1][4] == player and board_2[2][4] == player and board_2[3][4] == player and board_2[4][4] == player:
        return True

    elif board_2[0][0] == player and board_2[1][1] == player and board_2[2][2] == player and board_2[3][3] == player and board_2[4][4] == player:
        return True
    elif board_2[0][4] == player and board_2[1][3] == player and board_2[2][2] == player and board_2[3][1] == player and board_2[4][0] == player:
        return True

    else:
        return False


def main():  
    '''
Runs the main Tic-Tac-Toe game.

    Args:
        None.

    Returns:
        nothing

    '''  
    #Explains that this runs the whole game
    player1_score = 0                                                                    #Starts player 1's score at 0
    player2_score = 0                                                                    #Starts player 2's score at 0
    player1, player2 = get_player_info()                                                 #Gets both players' names
    size = choose_board_size()                                                           #Asks whether to play on a 3x3 or 5x5 board

    while True:  #Loops for each new round
        first, symbol = get_players_play_order(player1, player2)                         #Picks who goes first and their letter
        player1_symbol = symbol if first == player1 else ("O" if symbol == "X" else "X") #Sets player 1's letter
        player2_symbol = "O" if player1_symbol == "X" else "X"                           #Gives player 2 the other letter

        if size == 3:                                                                    #Runs if playing on a 3x3 board
            board = [["-", "-", "-"],  
                     ["-", "-", "-"],  
                     ["-", "-", "-"]]  
        
        else:  #Runs if playing on a 5x5 board
            board_2 = [["-", "-", "-", "-", "-"], 
                       ["-", "-", "-", "-", "-"], 
                       ["-", "-", "-", "-", "-"],  
                       ["-", "-", "-", "-", "-"],  
                       ["-", "-", "-", "-", "-"]]  

        turn = 0     #Starts the turn count at 0 for this round
        while True:  #Loops for each turn in the round
            current_player = [player2 if first == player1 else player1, first][turn % 2 - 1]           #Alternates turns wit player1 and 2, while also making sure that the moves alternate  # Picks whose turn it is based on `turn`
            player = player1_symbol if current_player == player1 else player2_symbol                   #Gets X or O for the player taking this turn

            if size == 3:  #Runs the 3x3 turn steps
                tic_tac_toe_board(board)  
                get_player_move(board, player) 
                winner = check_winner(board, player)  
            else:  #Runs the 5x5 turn steps
                five_by_five_tic_tac_toe_board(board_2) 
                get_player_move_5x5(board_2, player)  
                winner = check_winner_5x5(board_2, player)  

            if winner:  
                print_colored_text(current_player + " wins!", "green") 
                if current_player == player1: 
                    player1_score += 1  #Adds 1 to player 1's score
                else:  
                    player2_score += 1  # Adds 1 to player 2's score
                break  
            if check_draw(board if size == 3 else board_2):                                                #Depedning on the size of the board, the check board function will run through  # Checks if the board is full with no winner
                print_colored_text("It's a tie!", "yellow")  
                break  

            turn += 1                                                                                       #Adds 1 to the turn count for the next turn

        display_scoreboard(player1, player1_score, player2, player2_score)                                  #Shows the updated scores

     
        if not play_again(): 
            break  
        size = choose_board_size()  
main()