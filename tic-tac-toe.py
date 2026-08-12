#defining the board 
the_board={'7':' ', '8':' ', '9':' ',
           '4':' ', '5':' ', '6':' ',
           '1':' ', '2':' ', '3':' '}

board_keys=[keys for keys in the_board]

def printboard(board):
    print(board['7']+'|'+board['8']+'|'+board['9'])
    print('-+-+-')
    print(board['4']+'|'+board['5']+'|'+board['6'])
    print('-+-+-')
    print(board['1']+'|'+board['2']+'|'+board['3'])

def game():
    turn='X'
    count=0

    for i in range(10):
        printboard(the_board)
        print("It's your turn "+turn+" move to which turn? ")
        move=input()

        if the_board[move]==' ':
            the_board[move]= turn
            count+=1
        else:
            print("Place is already occupied. Choose again.")
            continue

        if count>5:
            wins=[('7','8','9'),
                  ('4','5','6'),
                  ('1','2','3'),
                  ('7','4','1'),
                  ('8','5','2'),
                  ('9','6','3'),
                  ('7','5','3'),
                  ('9','5','1'),]

            for a,b,c in wins:
                if the_board[a]==the_board[b]==the_board[c]!=' ':
                    print("Game over."+turn+"won")
                    break

        if count==9:
            print("Game over. Its a tie")
        if turn=='X':
            turn='0'
        else:
            turn='X'

    restart=input("Do you want to play again? (y/n): ")
    if restart=='y' and restart=='Y':
            for key in board_keys:
                the_board[key]=' '

            game()
game()
