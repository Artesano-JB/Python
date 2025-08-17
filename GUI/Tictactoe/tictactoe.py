from tkinter import *
import random 

global n 
n=3

def next_turn(row, column):
    global player

    if buttons[row][column]['text'] == '' and check_winner() is False:
        
        buttons[row][column]['text'] = player
        result = check_winner()
        

        if result is False:
            player = players[0] if player == players[1] else players[1]
            label.config(text= player + " turn")

        elif result is True:
            label.config(text=player + " wins!")

        elif result == "Tie":
            label.config(text="Tie!")


def check_winner():
    for mark in ['X', 'O']:

        for r in range(n):
            if all(buttons[r][c]['text'] == mark for c in range(n)):
                for c in range(n):
                    buttons[r][c].config(bg='green')
                return True 
            
        for c in range(n):
            if all(buttons[r][c]['text'] == mark for r in range(n)):
                for r in range(n):
                    buttons[r][c].config(bg='green')
                return True
            
        if all(buttons[i][i]['text'] == mark for i in range(n)):
            for i in range(n):
                buttons[i][i].config(bg='green')
            return True 
        
        if all(buttons[i][n-1-i]['text'] == mark for i in range(n)):
            for i in range(n):
                buttons[i][n-1-i].config(bg='green')
            return True

    #row_counter = [[0]*n,[0]*n]
    #column_counter = [[0]*n,[0]*n]
    #diagonal_counter = [[0,0], [0,0]]

    #for row in range(n):
    #    for column in range(n):

    #        mark = buttons[row][column]['text']

    #        if mark:
    #            player = 0 if mark == 'X' else 1#
    #            row_counter[player][row] += 1
    #            column_counter[player][column] += 1

    #            if row == column: #si es diagonal: row==column o su suma da la cantidad de rows o columns (diag inversa)
    #                diagonal_counter[player][0] += 1
    #            if row+column == n-1:
    #                diagonal_counter[player][1] += 1
    #        
    #for i in range(n): #revisar filas y columnas
    #    if row_counter[0][i] == n or row_counter[1][i] == n or column_counter[0][i] == n or column_counter[1][i] == n:
    #        return True 

    #for i in range(2): #revisar diagonales
    #    if diagonal_counter[0][0] == n or diagonal_counter[1][0] == n or diagonal_counter[0][1] == n or diagonal_counter[1][1] == n:
    #        return True
        
    if not empty_spaces(): #revisar espacios vacios
        return "Tie"
    else:
        return False

def empty_spaces():

    spaces = 9

    for row in range(n):
        for column in range(n):
            if buttons[row][column]['text'] != '':
                spaces -=1
    
    if spaces == 0:
        return False
    else:
        return True

def new_game():
    global player
    player = random.choice(players)

    label.config(text=player + " turn")

    for row in range(n):
        for column in range(n):
            buttons[row][column].config(text='', bg='white') 


window = Tk()
window.title("Tic-Tac-Toe")
players = ["X","O"]
player = random.choice(players)
buttons = [[0,0,0], 
           [0,0,0], 
           [0,0,0]]
label = Label(text=player + " turn", font=('consolas',40))
label.pack(side="top")

reset_button = Button(text="restart", font=('consolas',20), command=new_game)
reset_button.pack(side="top")

frame = Frame(window)
frame.pack()

for row in range(n):
    for column in range(n):
        buttons[row][column] = Button(frame, text="", font= ('consolas',20), width=5, height=2,
                                      command= lambda row=row, column=column: next_turn(row,column))
        buttons[row][column].grid(row=row, column=column)

window.mainloop()