from IPython.display import clear_output
import random

def display_board(board):
    
    #initialize values
    horizontal_spacer="-----------------"

    print('\n'*100) #clear_output()
    print(' ',board[1],' | ',board[2],' | ',board[3])
    print(horizontal_spacer)
    print(' ',board[4],' | ',board[5],' | ',board[6])
    print(horizontal_spacer)
    print(' ',board[7],' | ',board[8],' | ',board[9])

def player_input():

    choice='wrong'

    while choice not in ['X','O']:

        choice=input("Select your marker X or O: ").upper()

        if choice not in ['X','O']:
            print("Sorry! Please enter X or O!")
    print('You have chosen the marker {}'.format(choice))
    return choice

def place_marker(board, marker, position):
    
    board[position]=marker
    return board

def win_check(board, mark):

    return ([board[1],board[5],board[9]]==[mark,mark,mark] or #checking diagonal
    [board[3],board[5],board[7]]==[mark,mark,mark] or #checking diagonal
    [board[1],board[2],board[3]]==[mark,mark,mark] or #checking top row
    [board[4],board[5],board[6]]==[mark,mark,mark] or #checking middle row
    [board[7],board[8],board[9]]==[mark,mark,mark] or #checking bottom row
    [board[1],board[4],board[7]]==[mark,mark,mark] or #checking left column
    [board[2],board[5],board[8]]==[mark,mark,mark] or #checking middle column
    [board[3],board[6],board[9]]==[mark,mark,mark]) #checking right column

def choose_first():
    if random.randint(1,2)==1:
        return 'Player1'
    return 'Player2'

def space_check(board, position):

    #my original code
    #if board[position-1]==' ':
        #return True
    #return False

    #my code after i watching the solutions video
    return board[position]==' '

def full_board_check(board):
    
    #if ' ' in board:
        #return False
    #return True

    #return not ' ' in board
    #the above codes wont work since we are using an initial board with 10 spaces

    for i in range(1,10):
        if space_check(board,i):
            return False
    return True

def player_choice(board):
    
    choice='wrong'

    while choice not in ['1','2','3','4','5','6','7','8','9']:
        
        choice=input("Enter the position for your marker (1-9): ")
        
        if choice not in ['1','2','3','4','5','6','7','8','9']:
            print("Please enter a position from 1 to 9!")

        if not space_check(board,int(choice)):
            print("That position is taken! Please enter another position!")
            choice='wrong'
    
    return int(choice)

def replay():
    
    choice='wrong'

    while choice not in ['Y','N']:

        choice = input("Do you want to replay the game?: ").upper()

        if choice not in ['Y','N']:
            print("Please enter a valid choice!")

    if choice=='Y':
        return True
    else:
        return False
    

print('Welcome to Tic Tac Toe!')

while True:
    # Set the game up here
    game_board=[' ',' ',' ',' ',' ',' ',' ',' ',' ',' '] #or use game_board=[' ']*10
    players=['Player1','Player2']
    available_markers=['X','O']
    player_dict={'Player1':'','Player2':''}
    
    #choosing a player at random
    current_player = choose_first()
    print("{} your turn first!".format(current_player))

    #get marker choice from the first player
    first_player_marker = player_input()

    player_dict[current_player]=first_player_marker

    #remove the first player's marker choice from teh available markers
    players.pop(players.index(current_player))
    available_markers.pop(available_markers.index(first_player_marker))
    
    #assign the other marker to the next player
    next_player = players[0]
    second_player_marker = available_markers[0]
    player_dict[next_player]=second_player_marker
    print("Next player {}'s marker is {}".format(next_player,second_player_marker))

    players_ready=input("Ready to play? Y or N?").upper()

    if players_ready[0]=='Y':
        game_on=True
    else:
        game_on=False
    
    while game_on:
        #Player 1 Turn
        if not full_board_check(game_board):
            display_board(game_board)
            print("{}'s turn to place a marker! Your marker is: {}".format(current_player, player_dict[current_player]))
            
            current_player_choice = player_choice(game_board)
            game_board = place_marker(game_board,player_dict[current_player],current_player_choice)
            if win_check(game_board,player_dict[current_player]):
                display_board(game_board)
                print("Congratulations {}! You Win!".format(current_player))
                game_on=False
            else:
                #swap players
                #temp=current_player
                #current_player=next_player
                #next_player=temp
                current_player, next_player = next_player, current_player
            
        else:
            display_board(game_board)
            print("Game Over! The board is full!")
            game_on=False
        
        
        
        # Player2's turn.
            
            #pass
    
    if not replay():
        print("Thank you for playing the game :)")
        break
