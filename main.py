import pygame
from datetime import date

pygame.init()

# Initialise
SCREEN_HEIGHT = 1280
SCREEN_WIDTH = 780
screen = pygame.display.set_mode((SCREEN_HEIGHT, SCREEN_WIDTH))
clock = pygame.time.Clock()


startImg = pygame.image.load('startbutton.jpg').convert()
stopImg = pygame.image.load('stopbutton.jpg').convert()
font = pygame.font.SysFont("Verdana", 60)

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

startSeconds = 0
startMinutes = 0
stopSeconds = 0
stopMinutes = 0
minutes = 0

while True:

    for event in pygame.event.get():        
        if event.type == pygame.QUIT:
            pygame.quit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mousePosition = pygame.mouse.get_pos()

            if startButtonRect.collidepoint(mousePosition): 
                startSeconds = seconds
                startMinutes = minutes

            elif stopButtonRect.collidepoint(mousePosition):
                print(f"collided: {int(stopMinutes)} mins and {int(stopSeconds)} secs")
                stopSeconds = seconds
                stopMinutes = minutes
                print(f"collided: {int(stopMinutes)} mins and {int(stopSeconds)} secs")
                print(f"minutes: {minutes} : seconds: {seconds}")
    

                # If the seconds goes above 60, then you start from 0 again, only updating the minutes
                if not stopSeconds > 60:
                    medSessionFile = open('read.txt', 'a')
                    medSessionFile.write(f"Time: {str(int(stopMinutes))}:{str(stopSeconds)} Date: {date.today()}\n")    
                    medSessionFile.close()
                else:
                    print("ABOVE 60")
                    print(f"{int(stopMinutes)} mins {int(stopSeconds)} seconds")
                    stopSeconds = stopSeconds - 60 # 1min 70  (10 secs) --> 2min70 (10secs)
                    print(f"{int(stopMinutes)} mins {int(stopSeconds)} seconds") 
                    medSessionFile = open('read.txt', 'a')
                    medSessionFile.write(f"Time: {str(int(stopMinutes))}:{str(stopSeconds)} Date: {date.today()}\n")
                    medSessionFile.close()

                    


    screen.fill("white")
   
    startButtonRect = screen.blit(startImg, (200, 150))
    stopButtonRect = screen.blit(stopImg, (200, 500))

    ticks = pygame.time.get_ticks()
    seconds = ticks/1000 - startSeconds
    minutes = (ticks/1000)/60 - startMinutes

    

    while seconds > 60:
        seconds = seconds - 60

    print(f"seconds within while loop: {seconds}")

    if startSeconds > 0: 
        screen.blit(font.render(str(seconds), True, BLACK), (SCREEN_HEIGHT/2, SCREEN_WIDTH/2))
        screen.blit(font.render(str(int(minutes)), True, RED), (SCREEN_HEIGHT/2.15, SCREEN_WIDTH/2))
    elif startSeconds == 0:
        screen.blit(font.render(str(0), True, BLACK), (SCREEN_HEIGHT/2, SCREEN_WIDTH/2))
        screen.blit(font.render(str(0), True, RED), (SCREEN_HEIGHT/2.15, SCREEN_WIDTH/2))

    if startSeconds > 0 and stopSeconds > 0:
        screen.blit(font.render(str(stopSeconds), True, BLACK), (SCREEN_HEIGHT/2, SCREEN_WIDTH/3))
        screen.blit(font.render(str(int(stopMinutes)), True, RED), (SCREEN_HEIGHT/2.15, SCREEN_WIDTH/3))

    # apply the above changes to the display
    pygame.display.flip()

    clock.tick(60)

"""
1. make a stopwatch
 -start button
 -stop button
 -record time elapsed in seconds/minutes/hrs - timestamp
 -display time
 -save the time to a file with date
"""


"""

# A "save" will save the time to a database. Perhaps the screen shows 'current score' and 'high score' as well! 

# Since meditation quality is not just a factor of time, perhaps you should be able to journal and add thoughts.
# Like how did you feel, what did you discover/observe? What was the quality. 
# So instead of high score ones it can just show you random ones. It would be nice to be able to scroll thru the database like journal entries almost

"""