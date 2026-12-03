import random
import time

"""
┌───────────────────────────────────────────────────────────────────────────┐
│                              Battleship                                   │
├───────────────────────────────────────────────────────────────────────────┤
│Name: Joaquin Urrutia                                                      |
|Description: Numerous functions that replicate the game of Battleship      |
|Bugs: None known                                                           |
|Date: 12/1/2026                                                            |
|Bonuses: Ship not Dots                                                     |
|Log: Initial version: 11/2/2026                                            |                                                        
│                                                                           |
└───────────────────────────────────────────────────────────────────────────┘
"""


def color_text(text, color_name): 
    print(" ")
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
        'orange': '\033[38;5;208m',
        'purple': '\033[38;5;129m'
    }

    color_code = colors.get(color_name.lower(), '\033[37m')
    return f"{color_code}{text}\033[0m"
  


def input_colored_text(text, color):

    return input(color_text(text, color))


def user_displayed_battle_ship_board(battle_ship_board):
    '''
    Description:
        Prints the whole board including columns and rows. This board is the users.
    Args:
        battle_ship_board(list)
    
    Returns:
        None

    '''
    print("YOUR BOARD")
    print("-----------------------------------------")
    print(color_text("    1   2   3   4   5", "blue"))

    print("A", "|", battle_ship_board[0][0], "|", battle_ship_board[0][1], "|", battle_ship_board[0][2], "|", battle_ship_board[0][3], "|", battle_ship_board[0][4], "|")
    print("-------------------------")
    print("B", "|", battle_ship_board[1][0], "|", battle_ship_board[1][1], "|", battle_ship_board[1][2], "|", battle_ship_board[1][3], "|", battle_ship_board[1][4], "|")
    print("-------------------------")
    print("C", "|", battle_ship_board[2][0], "|", battle_ship_board[2][1], "|", battle_ship_board[2][2], "|", battle_ship_board[2][3], "|", battle_ship_board[2][4], "|")
    print("-------------------------")
    print("D", "|", battle_ship_board[3][0], "|", battle_ship_board[3][1], "|", battle_ship_board[3][2], "|", battle_ship_board[3][3], "|", battle_ship_board[3][4], "|")
    print("-------------------------")
    print("E", "|", battle_ship_board[4][0], "|", battle_ship_board[4][1], "|", battle_ship_board[4][2], "|", battle_ship_board[4][3], "|", battle_ship_board[4][4], "|")


def display_computer_board(computer_battle_ship_board ):
    '''
    Description:
        Prints the whole board including columns and rows. This board is the computers.
    Args:
        battle_ship_board(list)
    
    Returns
        None
    '''
    print("COMPUTER BOARD")
    print("-----------------------------------------")
    print(color_text("     1     2     3     4     5", "blue"))

    print("A", "|", computer_battle_ship_board[0][0], "|", computer_battle_ship_board[0][1], "|", computer_battle_ship_board[0][2], "|", computer_battle_ship_board[0][3], "|", computer_battle_ship_board[0][4], "|")
    print("-------------------------")
    print("B", "|", computer_battle_ship_board[1][0], "|", computer_battle_ship_board[1][1], "|", computer_battle_ship_board[1][2], "|", computer_battle_ship_board[1][3], "|", computer_battle_ship_board[1][4], "|")
    print("-------------------------")
    print("C", "|", computer_battle_ship_board[2][0], "|", computer_battle_ship_board[2][1], "|", computer_battle_ship_board[2][2], "|", computer_battle_ship_board[2][3], "|", computer_battle_ship_board[2][4], "|")
    print("-------------------------")
    print("D", "|", computer_battle_ship_board[3][0], "|", computer_battle_ship_board[3][1], "|", computer_battle_ship_board[3][2], "|", computer_battle_ship_board[3][3], "|", computer_battle_ship_board[3][4], "|")
    print("-------------------------")
    print("E", "|", computer_battle_ship_board[4][0], "|", computer_battle_ship_board[4][1], "|", computer_battle_ship_board[4][2], "|", computer_battle_ship_board[4][3], "|", computer_battle_ship_board[4][4], "|")


def display_blank_battle_ship_board(blank_battle_ship_board):
    '''
    Description:
        Prints the whole board including columns and rows. This board is displayed to the user as the computer board

    Args:
        blank_battle_ship_board(list)
    
    Returns:
        none

    '''
   
    print("COMPUTER BOARD")
    print("-----------------------------------------")
    print(color_text("    1   2   3   4   5", "blue"))
    
    print("A", "|", blank_battle_ship_board[0][0], "|", blank_battle_ship_board[0][1], "|", blank_battle_ship_board[0][2], "|", blank_battle_ship_board[0][3], "|", blank_battle_ship_board[0][4], "|")
    print("-------------------------")
    print("B", "|", blank_battle_ship_board[1][0], "|", blank_battle_ship_board[1][1], "|", blank_battle_ship_board[1][2], "|", blank_battle_ship_board[1][3], "|", blank_battle_ship_board[1][4], "|")
    print("-------------------------")
    print("C", "|", blank_battle_ship_board[2][0], "|", blank_battle_ship_board[2][1], "|", blank_battle_ship_board[2][2], "|", blank_battle_ship_board[2][3], "|", blank_battle_ship_board[2][4], "|")
    print("-------------------------")
    print("D", "|", blank_battle_ship_board[3][0], "|", blank_battle_ship_board[3][1], "|", blank_battle_ship_board[3][2], "|", blank_battle_ship_board[3][3], "|", blank_battle_ship_board[3][4], "|")
    print("-------------------------")
    print("E", "|", blank_battle_ship_board[4][0], "|", blank_battle_ship_board[4][1], "|", blank_battle_ship_board[4][2], "|", blank_battle_ship_board[4][3], "|", blank_battle_ship_board[4][4], "|")


def get_user_ship_location(battle_ship_board):
    '''
    Description:
        This function is getting the users ship location and sending the user ship information to the main

    Args:
        battle_ship_board(list)

    Returns:
        player_moves(int)
        message(str)

    '''
    player_moves = []
    counter = 0
    message = ""                                                                                              #empty string that eventually will store a message about the players ship placement

    #Until the user places 4 ships, the loop will continue
    while counter < 5:

        try:
            row = input("Enter Row (A-E): ").upper()

            if len(row) != 1 or row not in ["A", "B", "C", "D", "E"]:               #If the length of row is not 1 or not in the possible choice (A-E)
                message = "Invalid row. Please enter a letter between A and E."     #this message will be displayed to user to notify them of mistake
                print(message)
                continue

            column = int(input("Enter Column (1-5): ")) - 1                         #efficient way of getting integers of board to correspond with computer language. 

            if column < 0 or column > 4:                                            #sets a parameter of the range in wich the user can input           
                message = "Invalid column. Please enter a number between 1 and 5."
                print(message)
                continue

            row = ["A", "B", "C", "D", "E"].index(row)                              #converts the user letter input to a letter

            if battle_ship_board[row][column] != "-":                               #validates if user choice is already taken for ships
                message = "Location already chosen. Please choose another location."
                print(message)
                continue

            player_moves.append([row, column])                                       #adds the row and column to the ringally empty player_move list in the foramt row, column
            battle_ship_board[row][column] = "⛴"                                    #converst the choice of the user to a ship on battle_ship_board

            counter += 1
            message = "Ship successfully placed!"

        except ValueError:
            message = "Invalid column. Please enter a whole number between 1 and 5."
            print(message)

    return player_moves, message


def computer_ship_location(computer_battle_ship_board):
    '''
    Description:
        Randomly chooses integers that correspond with ship placments on the board. Moves stored as computer ship location
    Args:
       computer_battle_ship_board(list)

    Returns:
        computer_moves(int)
    '''
    computer_moves = []                                                           #empty list that will include compute ship locations in the format [row, column]
    counter = 0                                                                   #sets counter to 0

    #gets computer ship locations 5 times to get 5 ships. simultaneously checks if computer ship placement is possible.
    while counter < 5:

        row = random.randint(0, 4)                                                #randomly chooses an integer within 1-5
        column = random.randint(0, 4)                                             #randomly chooses a column within 1-5

        if computer_battle_ship_board[row][column] == "-":                        #makes sure the computer ship placmenet is possible

            computer_battle_ship_board[row][column] = "⛴"                       #replaces "-" with ⛴
            computer_moves.append([row, column])
            counter += 1

        if computer_battle_ship_board[row][column] != "-":
                        continue
        

    return computer_moves                                                         #saves computer moves and transports it to the main


def get_player_order(player1, player2):
    '''
    Description:
        Randomly chooses order between player1(user) and player2(computer) which were the varibles defined in the main

    Args:
       player1(str)- the user
       player2(str)- the computer

    Returns:
        first(str)-first player to move
    '''
    first = random.choice([player1, player2])                                        #randomly chooses from either player1(user) and player2(computer) for order of play                      
 
    return first      #saves this to main function


def player_attack_move(player1, blank_battle_ship_board):
    '''
    Description:
        Gets the attack move of player while constatnly checking if user input is valid. If the inputis not valid, the exact reasoning will be showed to user.

    Args:
        player1(str)- user
        blank_battle_ship_board(list)- player tracking board

    Returns:
        attack_row(int) 
        attack_column(int)
    '''
    rows = ["A", "B", "C", "D", "E"]

    while True:

        try:
            attack_row = input(f"{player1}, enter the row you want to attack (A-E): ").upper()

            if len(attack_row) != 1 or attack_row not in rows:                        #
                print("Invalid row. Please enter a letter between A and E.")
                continue

            attack_column = int(input(f"{player1}, enter the column (1-5): ")) - 1    #converts attack_column to integer

            if attack_column < 0 or attack_column > 4:
                print("Invalid column. Please enter a number between 1 and 5.")
                continue
 
            attack_row = rows.index(attack_row)                                       #converts the player's letter input (like "A" or "C") into its matching numeric row index (0 through 4)

            if blank_battle_ship_board[attack_row][attack_column] != "-":             #prevents re-attacking an already targeted spot
                print("Location already attacked. Please choose another location.")
                continue

            return attack_row, attack_column, "Valid attack."

        except ValueError:
            print("Invalid column. Please enter a whole number between 1 and 5.")

             
def computer_attack_move(battle_ship_board):
    '''
        Description:
            Randomly chooses integers that correpons to the battle_ship board. If its a valid choice, the attack on the user's board will be saved.
        
        Args:
           battle_ship_board(list)
    
        Returns:
            attack_row(int)
            attack_column(int)
            
        
    '''
    while True:
    
        attack_row = random.randint(0, 4)
        attack_column = random.randint(0, 4)

        if battle_ship_board[attack_row][attack_column] in ["⛴", "-"]:                       #checks if computer attack is valid by checking the useres board for ⛴ and "-"

            return attack_row, attack_column
        
    
def ship_hit_computer(battle_ship_board, attack_row, attack_column, computer_hits):
    '''
        Description:
            if the attack-row or attack_column from computer is a ship on the users board, replace the ship with grave. If its a "-" then replace that with ⚪

        Args:
           battle_ship_board(list)
           attack_row(int)
           attack_column(int)
           computer_hits(int)
    
        Returns:
            true- hit
            false- miss
            computer_hits(int)
   
    '''
    #if the computers attack_move hits a ship on player board, replace the ship witt graveyard of battle_ship_board (user board)

    if battle_ship_board[attack_row][attack_column] == "⛴":                                                              #if the attack_row and attack_column is a ship on user battle ship board, replace that slot  
    

        battle_ship_board[attack_row][attack_column] = "🪦"                                                              #replaces "⛴" with "🪦"     

        user_displayed_battle_ship_board(battle_ship_board)                                                               #displays board

        return True, computer_hits + 1                                                                                    #if hit, then +1 to player_hits is saved

    elif battle_ship_board[attack_row][attack_column] == "-":                                                             #if the attack_row and attack_column is empty, replace that slot of the computer_battle_board is empty 

        battle_ship_board[attack_row][attack_column] = "💨"

        user_displayed_battle_ship_board(battle_ship_board)

        return False, computer_hits + 0


def ship_hit_player(computer_battle_ship_board, attack_row, attack_column,blank_battle_ship_board, player_hits):
    '''
        Description:
            if the attack-row or attack_column from user is a ship on the computers board, replace the ship with grave. If its a "-" then replace that with ⚪. The blank battle ship board is in association with computer board

        Args:
           computer_battle_ship_board(list)
           attack_row(int)
           attack_column(int)
           blank_battle_ship_board(list)
           playerr_hits(int)

        Returns:
            true- hit
            false- miss
            computer_hits(int)
   
    ''' 
    #if the player's attack_move hits a ship on computer board, replace the ship wit graveyard and transfer that to display_battle_ship_board
    if computer_battle_ship_board[attack_row][attack_column] == "⛴":                                                #if the attack_row and attack_column is empty, replace that slot of the computer_battle_board has a ship 
    
        blank_battle_ship_board[attack_row][attack_column] = "🪦"                                                   #replaces "⛴" with "🪦"                                    

        display_blank_battle_ship_board(blank_battle_ship_board)
        
        return True, player_hits + 1                                                                                 #if hit, then +1 to player_hits is saved
  

    elif computer_battle_ship_board[attack_row][attack_column] == "-":                                               #if the attack_row and attack_column is empty, replace that slot of the computer_battle_board is empty 

        blank_battle_ship_board[attack_row][attack_column] = "💨"                                                    #replaces "-" with "⚪"

        display_blank_battle_ship_board(blank_battle_ship_board)

        return False, player_hits + 0                                                                                 #if miss, then no additon to player_hits is saved
  

def check_winner(player1, player2, computer_hits, player_hits, game_over):
    '''
        Description:
            Checks for winner depending on the player_hits and computer_hits scores
        Args:
           player1(str)
           player2(str)
           computer_hits(int)
           player_hits(int)
           game_over(bool)
          
        Returns:
            returns a string of who wins
    ''' 
    #
    if player_hits == 5:
        return f"{player1} wins and {player2} loses"

    elif computer_hits == 5:
        return f"{player2} wins and {player1} loses"

    if game_over:
        if computer_hits > player_hits:
            return f"{player2} wins! Computer had {computer_hits} hits, while {player1} had {player_hits} hits."

        elif player_hits > computer_hits:
            return f"{player1} wins! You had {player_hits} hits, while the computer had {computer_hits} hits."

        else:
            return f"Tie game! Both {player1} and {player2} had {player_hits} hits."
    
   
    
def main():
    '''
        Description:
            entry point
        Args:
            none

        Returns:
            none
   
    ''' 
    player1 = input("Input your username:   ")                      #player1 (user)  is defined by the username the user chooses to have     
    player2 = "computer"                                            #variable for computer

    formatted_text = color_text(f"Ok {player1} this is how the game works,", "red")

    print(formatted_text)

    time.sleep(2)
    print(color_text("This is a game of battle ships. ", "orange"))
    time.sleep(2)
    print(color_text("You and your AI opponent will place 5 ships 1 space each on a 5x5 board.", "yellow"))
    time.sleep(2)
    print(color_text("Good luck!", "green"))
    time.sleep(2)

    battle_ship_board = [
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"]
    ]

    computer_battle_ship_board = [
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"]
    ]

    blank_battle_ship_board = [
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"],
        ["-", "-", "-", "-", "-"]
    ]

    user_displayed_battle_ship_board(battle_ship_board)

    time.sleep(1)
    print(color_text("place your ships!!", "blue"))

    ship_locations, placement_msg = get_user_ship_location(battle_ship_board)
    print(placement_msg)

    print(color_text("Your ships have been saved:", "purple"))

    user_displayed_battle_ship_board(battle_ship_board)
    print("----------------------------------------")
    print('                            ')
    print("Getting computer ship locations.")
    time.sleep(1)
    print("Getting computer ship locations..")
    time.sleep(1)
    print("Getting computer ship locations...")
    time.sleep(1)

    computer_ships = computer_ship_location(computer_battle_ship_board)

    print("ships have been placed")

    print("Randomly choosing order of player.")
    time.sleep(1)
    print("Randomly choosing order of player..")
    time.sleep(1)
    print("Randomly choosing order of player...")
    time.sleep(1)

    first = get_player_order(player1, player2)

    print(first, "goes first!")
    print("Ok to determine hits and misses, here is a key:" "💨 = MISS" "|""🪦 = HIT")
    
    display_blank_battle_ship_board(blank_battle_ship_board)
    moves = 0
    player_hits = 0
    computer_hits = 0

   
    while moves < 35:         #I chose 35 because when I tested 20, niether player ever won (I also orignally had 4 ships)                                                                                       

        #Player move
        attack_row, attack_column, msg = player_attack_move(player1, blank_battle_ship_board)
        print(msg)


        hit, player_hits = ship_hit_player(computer_battle_ship_board,attack_row, attack_column,blank_battle_ship_board,player_hits)              #sets "hit" and "player_hits" as the result of ship_hit_player, "hit" being the place holder for true and false, and "computer_hits" when the hit is true.

        moves += 1

        #Check Winner
        winner = check_winner(player1, player2, computer_hits, player_hits, game_over=(moves >= 35))                                              #Checks if a player sank all 5 ships or if the move limit is reached, returning a win/tie message or None                                      

        if winner:
            print(winner)
            break

        #Computer Move
        print("Computer's turn!")
        time.sleep(1)

        attack_row, attack_column = computer_attack_move(battle_ship_board)

        print("Computer attacks row", attack_row + 1, "column", attack_column + 1)

        hit, computer_hits = ship_hit_computer(battle_ship_board,attack_row,attack_column,computer_hits)                                         #sets "hit" and "computer_hits" as the result of ship_hit_computer, "hit" being the place holder for true and false, and "computer_hits" when "hit" is true.

        moves += 1

        # CHECK WINNER
        winner = check_winner(player1, player2, computer_hits, player_hits, game_over=(moves >= 35))                                              #Checks if a player sank all 5 ships or if the move limit is reached, returning a win/tie message or None

        if winner:
            print(winner)
            break

main()