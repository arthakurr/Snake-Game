import pygame as pg
import random
pg.init()

GAME_WIDTH, GAME_HEIGHT = 600, 400 #game area dimensions
SCORE_HEIGHT = 50
WIDTH, HEIGHT = GAME_WIDTH, GAME_HEIGHT + SCORE_HEIGHT #total window dimensions
SIZE = (WIDTH, HEIGHT)
screen = pg.display.set_mode(SIZE)

#colours for the hungry snake game
LIGHT_GREEN = (170, 215, 81) 
DARK_GREEN = (162, 209, 73)
BLUE = (66, 135, 245)
WHITE = (255, 255, 255)
DARKER_GREEN = (83, 141, 78)
RED = (255, 0, 0)
SCORE_BG = (50, 50, 50)

clock = pg.time.Clock() #a clock object that controls the snake's speed

block_size = 20 #size of each grid block/snake



apple_img = pg.image.load("apple.png") #loads the apple image
apple_img = pg.transform.scale(apple_img, (block_size, block_size)) #makes picture to match the blocks size

font = pg.font.SysFont('Arial', 30) #the font for the game

obstacles = [(200, 200), (300, 100), (100, 300)] #obstacle positions

try: #tries to read the highscore from the highscore.txt file
    with open("highscore.txt", "r") as f: #opens it in read mode
        high_score = int(f.read()) #reads the score as a integer

#if the file is not found or can not be read then set the high score as 0
except:
    high_score = 0



def draw_grid(): #function that draws the checkboard pattern
    for row in range(0, GAME_HEIGHT // block_size): # the row
        for col in range(0, GAME_WIDTH // block_size): # the column
            colour = LIGHT_GREEN if (row + col) % 2 == 0 else DARK_GREEN #other colours for the checkerboard pattern
            pg.draw.rect(screen, colour, (col * block_size, row * block_size + SCORE_HEIGHT, block_size, block_size)) #draws a retangle
            
def draw_border(): # draws the border around the game grid
    pg.draw.rect(screen, DARKER_GREEN, (0, SCORE_HEIGHT, GAME_WIDTH, GAME_HEIGHT), block_size)
    
def draw_snake(snake): # draws the snake
    for idx, part in enumerate(snake):#loops through all of the segments of the snake
        pg.draw.rect(screen, BLUE, (part[0], part[1] + SCORE_HEIGHT, block_size, block_size))
        if idx == len(snake) - 1: 
            eye_size = 4 # eye size
            eye_offset = 5 #offset for eye position
            pg.draw.circle(screen, WHITE, (part[0] + eye_offset, part[1] + SCORE_HEIGHT + eye_offset), eye_size) #left eye 
            pg.draw.circle(screen, WHITE, (part[0] + block_size - eye_offset, part[1] + SCORE_HEIGHT + eye_offset), eye_size) #right eye
            
            
def draw_obstacles(): #draws the obstacles
    for obs in obstacles:
        pg.draw.rect(screen, RED, (obs[0], obs[1] + SCORE_HEIGHT, block_size, block_size))
     
def draw_score_area(score): #draws the score area 
    pg.draw.rect(screen, SCORE_BG, (0, 0, WIDTH, SCORE_HEIGHT))
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (block_size, SCORE_HEIGHT // 2 - score_text.get_height() // 2))
    high_score_text = font.render(f"High Score: {high_score}", True, WHITE)
    screen.blit(high_score_text, (WIDTH - high_score_text.get_width() - block_size, SCORE_HEIGHT // 2 - high_score_text.get_height() // 2))  


def show_menu(): # displays instructions
    screen.fill(DARK_GREEN) # fills the screen with green
    title = font.render("Welcome to Hungry Snake!", True, WHITE) # welcome title
    #list of instructuons for the player
    instructions = [
        "Use arrow keys to move.",
        "Eat the apple to grow.",
        "Avoid red blocks and walls.",
        "Don't run into yourself.",
        "Press 1 for Easy, 2 for Medium, 3 for Hard"
        ]
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 50)) #center and display title
    for i, line in enumerate(instructions):
        text = font.render(line, True, WHITE)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, 100 + i*30))
    pg.display.update() #update the display to show menu
    return wait_for_difficulty() #wait for the player to select the difficulty
        
def wait_for_difficulty(): #function to wait for the difficulity
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                exit(0)
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_1: #if 1 is pressed
                    return 6 #Easy
                if event.key == pg.K_2: #if 2 is pressed
                    return 10 #Medium               
                if event.key == pg.K_3: #if 3 is pressed
                    return 14 #Hard                   

def wait_for_key_or_restart(): #function to wait for a key to be pressed
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                exit(0)
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_r: #if r is pressed restart
                    return "restart"
                if event.key == pg.K_q: #if q is pressed quit
                    pg.quit()
                    exit(0)


def show_game_over(): #function that displays game over screen
    over_text = font.render("Game Over!", True, RED)
    restart_text = font.render("Press R to restart or Q to quit", True, WHITE)
    screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2 - 30))
    screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 10))

def game_loop(speed): # main game loop function
    global high_score
    x = GAME_WIDTH // 2
    y = GAME_HEIGHT // 2
    x_change = 0
    y_change = 0
    snake = [(x, y)]
    snake_length = 1

    food_x = random.randint(1, (GAME_WIDTH - block_size * 2) // block_size) * block_size
    food_y = random.randint(1, (GAME_HEIGHT - block_size * 2) // block_size) * block_size
    score = 0
    game_over = False
    
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                exit(0)
            if event.type == pg.KEYDOWN:
                if (event.key == pg.K_LEFT and x_change == 0 and not (len(snake) > 1 and snake[-2][0] == snake[-1][0] - block_size)):
                    x_change = -block_size #moves left
                    y_change = 0 # stops vertical movement
                if (event.key == pg.K_RIGHT and x_change == 0 and not (len(snake) > 1 and snake[-2][0] == snake[-1][0] + block_size)):
                    x_change = block_size # move right
                    y_change = 0 # stops vertical movement
                if (event.key == pg.K_UP and y_change == 0 and not (len(snake) > 1 and snake[-2][1] == snake[-1][1] - block_size)):
                    y_change = -block_size # move up
                    x_change = 0 # stops horizontal movement
                if (event.key == pg.K_DOWN and y_change == 0 and not (len(snake) > 1 and snake[-2][1] == snake[-1][1] + block_size)):
                    y_change = block_size # move down
                    x_change = 0 # stops horizontal movement
                    
        if not game_over:
            x += x_change
            y += y_change
             # if snake hits border
            if x < block_size or x >= GAME_WIDTH - block_size or y < block_size or y >= GAME_HEIGHT - block_size:
                game_over = True
            for part in snake[:-1]:
                if part == (x,y):  # if snake hits itself
                    game_over = True
                    
            if (x,y) in obstacles:  # if snake hits obstacles
                game_over = True
                
            if x == food_x and y == food_y: # if the snake eats food
                snake_length += 1 # increase the length
                score += 1 # increase score
                while True:
                    food_x = random.randint(1, (GAME_WIDTH - block_size * 2) // block_size) * block_size
                    food_y = random.randint(1, (GAME_HEIGHT - block_size * 2) // block_size) * block_size
                    if (food_x, food_y) not in snake and (food_x, food_y) not in obstacles:
                        break
                    
            snake.append((x, y)) # add new position to snake
            if len(snake) > snake_length: # if snake is longer then it should be
                del snake [0] # remove the oldest segment 
                
        draw_grid() # draws grid
        draw_border() # draws border
        screen.blit(apple_img, (food_x, food_y + SCORE_HEIGHT)) # draws food
        draw_snake(snake) # draws snake
        draw_obstacles() # draws obstacles
        draw_score_area(score) # draw score area
        
        
        if game_over: # if the game is over
            show_game_over() # show game over screen
            pg.display.update() #update the display
            result = wait_for_key_or_restart()
            if score > high_score: # if the score is higher then the high score
                high_score = score # update score
                with open("highscore.txt", "w") as f: # open highscore file in write mode
                    f.write(str(high_score))  # write the new high score
            if result == "restart":  # if player wants to restart
                return  # returns to menu
        
        pg.display.update()  # update display
        clock.tick(speed)  # control game snake speed
        
show_menu()  #  shows the initial menu
while True: 
    speed = show_menu()  #  show menu and get the selected speed
    game_loop(speed) # start the game with the player selected speed