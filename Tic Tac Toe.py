if __name__ == "__main__":
    import sys
    import pygame
    import numpy as np
    pygame.init()

    #Dimensions
    width = 300
    height = 300
    line_width = 5
    columns = 3
    rows = 3
    square_size = width // columns
    circle_radius = square_size // 3
    circle_width = 15
    cross_width = 25

    #Colours
    white = (255, 255, 255)
    red = (255, 0, 0)
    gray = (180, 180, 180)
    black = (0, 0, 0)
    green = (0, 255, 0)

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Tic Tac Toe")
    screen.fill(black)

    board = np.zeros((rows, columns))

    def draw_lines(colour=white):
        for count in range(1,rows):
            pygame.draw.line(screen, colour, (0, count*square_size), (width, count*square_size),line_width)
            pygame.draw.line(screen, colour, (count * square_size,0), (count * square_size,width,),line_width)

    def draw_figures(colour=white):
        for row in range(rows):
            for column in range(columns):
                if board[row][column] == 1:
                    pygame.draw.circle(screen,colour,(int(column*square_size+square_size//2),int(row*square_size+square_size//2)),circle_radius,circle_width)
                elif board[row][column] == 2:
                    pygame.draw.line(screen,colour,(column*square_size+square_size//4,row*square_size+square_size//4),(column*square_size+3*square_size//4,row*square_size+3*square_size//4),cross_width)
                    pygame.draw.line(screen, colour,
                                     (column * square_size + square_size // 4, row * square_size + 3*square_size // 4),
                                     (column * square_size + 3 * square_size // 4,
                                      row * square_size + square_size // 4),cross_width)
    def mark_square(row,column,player):
        board[row][column] = player

    def available_square(row,column,):
        return board[row][column] == 0

    def is_board_full(check_board=board):
        for row in range(rows):
            for column in range(columns):
                if check_board[row][column] == 0:
                    return False
        return True

    def check_win(player,check_board=board):
        for column in range(columns):
            if check_board[0][column] == player and check_board[1][column] == player and check_board[2][column] == player:
                return True

        for row in range(rows):
            if check_board[row][0] == player and check_board[row][1] == player and check_board[row][2] == player:
                return True

        if check_board[0][0] == player and check_board[1][1] == player and check_board[2][2] == player:
            return True

        if check_board[0][2] == player and check_board[1][1] == player and check_board[2][0] == player:
            return True

        return False

    def minimax(minimax_board,depth,is_maximizing):
        if check_win(2,minimax_board):
            return float('inf')
        elif check_win(1,minimax_board):
            return float('-inf')
        elif is_board_full(minimax_board):
            return 0

        if is_maximizing:
            best_score = -9001
            for row in range(rows):
                for column in range(columns):
                    if minimax_board[row][column] == 0:
                        minimax_board[row][column] = 2
                        score = minimax(minimax_board,depth+1,False)
                        minimax_board[row][column] = 0
                        best_score = max(score,best_score)
            return best_score
        else:
            best_score = 9001
            for row in range(rows):
                for column in range(columns):
                    if minimax_board[row][column] == 0:
                        minimax_board[row][column] = 1
                        score = minimax(minimax_board, depth + 1, True)
                        minimax_board[row][column] = 0
                        best_score = min(score, best_score)
            return best_score

    def best_move():
        best_score = -9001
        move = (-1,-1)
        for row in range(rows):
            for column in range(columns):
                if board[row][column] == 0:
                    board[row][column] = 2
                    score = minimax(board,0,False)
                    board[row][column] = 0
                    if score > best_score:
                        best_score = score
                        move = (row,column)

        if move != (-1,-1):
            mark_square(move[0],move[1],2)
            return True
        return False

    def restart_game():
        screen.fill(black)
        draw_lines()
        for row in range(rows):
            for column in range(columns):
                board[row][column] = 0

    draw_lines()

    player = 1
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and game_over == False:
                mouseX = event.pos[0] // square_size
                mouseY = event.pos[1] // square_size

                if available_square(mouseY,mouseX):
                    mark_square(mouseY,mouseX,player)
                    if check_win(player):
                        game_over = True
                    player = player%2+1

                    if game_over == False:
                        if best_move():
                            if check_win(2):
                                game_over = True
                            player = player%2+1

                    if game_over == False:
                        if is_board_full(board):
                            game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    restart_game()
                    game_over = False
                    player = 1

        if game_over == False:
            draw_figures()
        else:
            if check_win(1):
                draw_figures(green)
                draw_lines(green)
            elif check_win(2):
                draw_figures(red)
                draw_lines(red)
            else:
                draw_figures(gray)
                draw_lines(gray)

        pygame.display.update()
