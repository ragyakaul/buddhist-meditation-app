import pygame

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

while True:

    for event in pygame.event.get():        
        if event.type == pygame.QUIT:
            pygame.quit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mousePosition = pygame.mouse.get_pos()

            if startButtonRect.collidepoint(mousePosition): 
                startSeconds = seconds
                startMinutes = minutes
                startTime = f"bunu: {startMinutes} seconds: {startSeconds}"
                print(startTime)

            elif stopButtonRect.collidepoint(mousePosition):
                stopSeconds = seconds
                stopMinutes = minutes
                stopTime = f"Bubli: {stopMinutes} seconds: {stopSeconds}"
                print(stopTime)

    screen.fill("white")
   
    startButtonRect = screen.blit(startImg, (200, 150))
    stopButtonRect = screen.blit(stopImg, (200, 500))

    ticks = pygame.time.get_ticks()
    seconds = ticks/1000 - startSeconds
    minutes = (ticks/1000)/60 - startMinutes
    print(f"Seconds: {seconds}")
    print(f"MINUTES: {minutes}")

    if startSeconds > 0: 
        screen.blit(font.render(str(seconds), True, BLACK), (SCREEN_HEIGHT/2, SCREEN_WIDTH/2))
        screen.blit(font.render(str(int(minutes)), True, BLACK), (SCREEN_HEIGHT/2.15, SCREEN_WIDTH/2))
    elif startSeconds == 0:
        screen.blit(font.render(str(0), True, BLACK), (SCREEN_HEIGHT/2, SCREEN_WIDTH/2))
        screen.blit(font.render(str(0), True, BLACK), (SCREEN_HEIGHT/2.15, SCREEN_WIDTH/2))

    # classes is getting confusing for me so erasing both button stopwatch class, so ill write out again what to do in this function (come back to it after rough functionality)
    # when the start button is clicked, we save the value of the ticks at that moment in time in a variable called starttim

    # startButton.draw()
    # stopButton.draw()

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