import random
import time
from game import TicTacToeGame
from copy import deepcopy 


class Player:
    def __init__(self,mark):
        self.mark = mark

    def get_move(self, game):
        while True:
            try:
                row, col = input().split(",")
                row = int(row.strip())
                col = int(col.strip())
                if game.position_is_valid(row, col):
                    return row, col
                else:
                    print("You can't go there - try again!")
            except:
                print("Invalid input, try again")

class AIRandomPlayer:
    def __init__(self, mark ):
        self.mark = mark

    def get_move(self, game):

        available_spaces = game.get_available_spaces()
        row, col = random.choice(available_spaces)
                
        return(row,col)
    

class PeekAheadAIPlayer(Player):
    def __init__(slef, mark):
        super().__init__(mark)

    def print_mood(self):
        print("Shhhhhh......Im looking into the future")
        time.sleep(1)

    
    def get_move(self, game):
        available_spaces = game.get_available_spaces()

        for row, col in available_spaces:
            future_game = TicTacToeGame()
            future_game.board = deepcopy(game.board)
            board = deepcopy(game.board)
            board[row][col] = self.mark

            future_game.board[row][col] = self.mark
            if future_game.check_win(self.mark):
                return row, col
            

        row, col = random.choice(available_spaces)
        return(row,col)
    
        