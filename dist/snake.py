import pygame;
import random;
import os;
pygame.mixer.init()

pygame.init();
screen_width = 900
screen_height = 600
#color;
white= (255,255,255)
red = (255,0,0)
black = (0,0,0)
green = (0,255,0)
blue = (0,0,255)
purple = (255,0,255)
#gamewindow display
gameWindow = pygame.display.set_mode((screen_width,screen_height));
# game title
pygame.display.set_caption("Snake-game")
pygame.display.update();
font = pygame.font.SysFont(None,55);
bgimg = pygame.image.load("gbg.jpg");
bgimg = pygame.transform.scale(bgimg,(screen_width,screen_height)).convert_alpha();
def text_screen(text,color,x,y):
    screen_text=font.render(text,True,color);
    gameWindow.blit(screen_text,[x,y]);
def plot_snake(gameWindow,color,snk_list,snake_size):
    # print(snk_list);
    for x,y in snk_list:
        pygame.draw.rect(gameWindow,color,[x,y,snake_size,snake_size])
clock = pygame.time.Clock();
# game loop
def welcome():
    exit_game=False;
    while not exit_game:
        gameWindow.fill(white);
        gameWindow.blit(bgimg);
        text_screen("Welcome to snakes game",blue,250,250);
        text_screen("Press space to start",blue,250,290);
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game=True;
            if event.type == pygame.KEYDOWN:
                if event.key ==pygame.K_SPACE:
                    gameloop();
        pygame.display.update();
        clock.tick(60);


def gameloop():
    exit_game = False;
    game_over = False;
    snake_x=45;
    snake_y=55;
    snake_size=30;
    food_size=25;
    velocity_x=0;
    velocity_y=0;
    init_velocity=5;
    food_x=random.randint(20,int(screen_width/1.5));
    food_y=random.randint(20,int(screen_height/1.5));
    fps = 60;
    score = 0;
    snk_list=[];
    snk_length=1;
    # check if highscore file exist
    if (not os.path.exists("highscore.txt")):
        with open("highscore.txt","w") as f:
            f.write("0");
    with open("highscore.txt","r") as f:
        highscore=f.read();
        highscore=int(highscore);
    while not exit_game:
        if game_over:
            with open("highscore.txt","w") as f:
                f.write(str(highscore));
            gameWindow.fill(white);
            gameWindow.blit(bgimg);
            text_screen("Game over! press Enter to try again",red,100,250)
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game=True;
                if event.type==pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game_over=False;
                        welcome();
        else:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    exit_game=True;
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity;
                        velocity_y = 0;
                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity;
                        velocity_y = 0; 
                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity;
                        velocity_x = 0;
                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity;
                        velocity_x=0;
                    if event.key == pygame.K_q:
                        score+=5;
            snake_x+=velocity_x;
            snake_y+=velocity_y;
            if abs(snake_x-food_x)<25 and abs(snake_y-food_y)<25:
                pygame.mixer.music.load('beep.mp3')
                pygame.mixer.music.play();
                score+=10;
                food_x=random.randint(20,int(screen_width/1.5));
                food_y=random.randint(20,int(screen_height/1.5));
                snk_length+=5;
                if score > highscore:
                    highscore = score
            gameWindow.fill(white);
            gameWindow.blit(bgimg);
            text_screen("Score:"+str(score)+" Highscore:"+str(highscore),green,5,5)
            pygame.draw.rect(gameWindow,red,[food_x,food_y,food_size,food_size]);
            head = [];
            head.append(snake_x);
            head.append(snake_y);
            snk_list.append(head);
            if len(snk_list)>snk_length:
                del snk_list[0]
            if head in snk_list[:-1]:
                game_over=True;
                pygame.mixer.music.load('gameover.mp3')
                pygame.mixer.music.play();
            if snake_x<0 or snake_x>screen_width or snake_y<0 or snake_y>screen_height:
                game_over=True;
                pygame.mixer.music.load('gameover.mp3')
                pygame.mixer.music.play();
            plot_snake(gameWindow,purple,snk_list,snake_size)
        pygame.display.update();
        clock.tick(fps);
    pygame.quit()
    quit();
welcome();