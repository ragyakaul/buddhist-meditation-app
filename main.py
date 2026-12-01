import pygame
from datetime import date

pygame.init()

# Initialise
#SCREEN_WIDTH = 1280
#SCREEN_HEIGHT = 780
SCREEN_WIDTH = 1199
SCREEN_HEIGHT = 670
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

backgroundImg = pygame.image.load('buddhistappbg.jpg').convert()
containerImg = pygame.image.load('retropopup.jpg').convert()
startImg = pygame.image.load('startbutton.jpg').convert()
stopImg = pygame.image.load('stopbutton.jpg').convert()
font = pygame.font.SysFont("Verdana", 60)


startImg = pygame.transform.scale(startImg, (0.25 * SCREEN_WIDTH, 0.125 * SCREEN_HEIGHT))
stopImg = pygame.transform.scale(stopImg, (0.25 * SCREEN_WIDTH, 0.125 * SCREEN_HEIGHT))
containerImg = pygame.transform.scale(containerImg, (0.65 * SCREEN_WIDTH, 0.75 * SCREEN_HEIGHT ))

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARKPINK = (231, 84, 128)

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

    screen.blit(backgroundImg, (0, 0))
    screen.blit(containerImg, (0.2*SCREEN_WIDTH, 0.2*SCREEN_HEIGHT))
    startButtonRect = screen.blit(startImg, (0.25*SCREEN_WIDTH, 0.75*SCREEN_HEIGHT))
    stopButtonRect = screen.blit(stopImg, (0.55*SCREEN_WIDTH, 0.75*SCREEN_HEIGHT))

    ticks = pygame.time.get_ticks()
    seconds = ticks/1000 - startSeconds
    minutes = (ticks/1000)/60 - startMinutes

    

    while seconds > 60:
        seconds = seconds - 60

    print(f"seconds within while loop: {seconds}")

    if startSeconds > 0: 
        screen.blit(font.render(str(seconds), True, DARKPINK), (0.45 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.43 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(minutes)), True, DARKPINK), (0.4 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
    elif startSeconds == 0:
        screen.blit(font.render(str(0.00), True, DARKPINK), (0.45 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.43 * SCREEN_WIDTH, 0.495* SCREEN_HEIGHT))
        screen.blit(font.render(str(0), True, DARKPINK), (0.4 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))

    if startSeconds > 0 and stopSeconds > 0:
        screen.blit(font.render(str(stopSeconds), True, DARKPINK), (0.45 * SCREEN_WIDTH, 0.6 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.43 * SCREEN_WIDTH, 0.595 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(stopMinutes)), True, DARKPINK), (0.4 * SCREEN_WIDTH, 0.6 * SCREEN_HEIGHT))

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