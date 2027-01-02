import pygame
from datetime import date
from enum import Enum
import math
import time

pygame.init()

# Program state
class GameState(Enum):
    PRE_MEDITATION = 0
    DURING_MEDITATION = 1
    STOP_MEDITATION = 2
    SAVE_MEDITATION = 3
    HIGH_SCORE = 4
    QUIT_GAME = 5
    
SCREEN_WIDTH = 1199
SCREEN_HEIGHT = 670
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# IMAGES 
backgroundImg = pygame.image.load('buddhistappbg.jpg').convert()
containerImg = pygame.image.load('retropopup.jpg').convert()
startImg = pygame.image.load('startbutton.jpg').convert()
stopImg = pygame.image.load('stopbutton.jpg').convert()
saveImg = pygame.image.load('save.jpg').convert()
resetImg = pygame.image.load('reseticon.jpg').convert()

font = pygame.font.SysFont("Verdana", 60)
fontText = pygame.font.SysFont("Verdana", 20)

# IMAGE SIZE
startImg = pygame.transform.scale(startImg, (0.25 * SCREEN_WIDTH, 0.125 * SCREEN_HEIGHT))
stopImg = pygame.transform.scale(stopImg, (0.25 * SCREEN_WIDTH, 0.125 * SCREEN_HEIGHT))
containerImg = pygame.transform.scale(containerImg, (0.65 * SCREEN_WIDTH, 0.75 * SCREEN_HEIGHT ))
saveImg = pygame.transform.scale(saveImg, (0.25 * SCREEN_WIDTH, 0.125 * SCREEN_HEIGHT))
resetImg = pygame.transform.scale(resetImg, (0.15 * SCREEN_HEIGHT, 0.15 * SCREEN_HEIGHT))

# COLORS
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARKPINK = (231, 84, 128)

# Variables required for further processing
startSeconds = 0
startMinutes = 0
stopSeconds = 0
stopMinutes = 0
minutes = 0
stopCount = 0
currentState = GameState.PRE_MEDITATION
startButtonClicked = False
startofMeditationTimeStampMs = 0
stopofMeditationTimeStampMs = 0
startButtonRect = pygame.Rect(0, 0, 0, 0)
stopButtonRect = pygame.Rect(0, 0, 0, 0)
saveButtonRect = pygame.Rect(0, 0, 0, 0)
resetButtonRect = pygame.Rect(0, 0, 0, 0)

meditationDurationM = 0
meditationDurationS = 0



def input(pygame_events) -> GameState:
    for event in pygame_events:
        if event.type == pygame.QUIT:
            return GameState.QUIT_GAME
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mousePosition = pygame.mouse.get_pos()

            if startButtonRect.collidepoint(mousePosition): 
                return GameState.DURING_MEDITATION

            elif stopButtonRect.collidepoint(mousePosition) and stopCount == 0:
                return GameState.STOP_MEDITATION

            elif saveButtonRect.collidepoint(mousePosition):
                return GameState.SAVE_MEDITATION

            elif resetButtonRect.collidepoint(mousePosition):
                return GameState.PRE_MEDITATION

            

def processing(newState: GameState):
    global currentState 
    global startofMeditationTimeStampMs
    global stopofMeditationTimeStampMs
    global stopMeditationS
    global stopMeditationM
    global meditationDurationM
    global meditationDurationS

    meditationDurationMs = pygame.time.get_ticks() - startofMeditationTimeStampMs

    tempMeditationDurationS = meditationDurationMs/1000
    meditationDurationM = math.floor(tempMeditationDurationS/60)
    meditationDurationS = round(tempMeditationDurationS % 60, 2)

    stopMeditationMs = stopofMeditationTimeStampMs - startofMeditationTimeStampMs
    tempStopMeditationS = stopMeditationMs/1000
    stopMeditationM = math.floor(tempStopMeditationS/60)
    stopMeditationS = round(tempStopMeditationS % 60, 2)

    if currentState == GameState.PRE_MEDITATION and newState == GameState.DURING_MEDITATION:
        startofMeditationTimeStampMs = pygame.time.get_ticks()
        pygame.mixer.Sound('vintage-button-click.mp3').play()
        currentState = GameState.DURING_MEDITATION

    elif newState == GameState.PRE_MEDITATION:
        pygame.mixer.Sound('vintage-button-click.mp3').play()
        currentState = GameState.PRE_MEDITATION 

    elif currentState == GameState.DURING_MEDITATION and newState == GameState.STOP_MEDITATION:
        stopofMeditationTimeStampMs = pygame.time.get_ticks()
        pygame.mixer.Sound('vintage-button-click.mp3').play()
        currentState = GameState.STOP_MEDITATION

    elif currentState == GameState.STOP_MEDITATION and newState == GameState.SAVE_MEDITATION:
        pygame.mixer.Sound('vintage-button-click.mp3').play()
        currentState = GameState.SAVE_MEDITATION
        
    elif currentState == GameState.SAVE_MEDITATION:
        pygame.mixer.Sound('vintage-button-click.mp3').play()
        medSessionFile = open('medsessions.csv', 'a')
        medSessionFile.write(f"{date.today()},{str(int(stopMeditationM))}:{str(stopMeditationS)}\n")
        medSessionFile.close()
        currentState = GameState.HIGH_SCORE

    elif currentState == GameState.HIGH_SCORE and newState == GameState.PRE_MEDITATION:
        currentState = GameState.PRE_MEDITATION

    elif newState == GameState.QUIT_GAME:
        pygame.quit()



    
        
    

def render():
    global currentState
    global startofMeditationTimeStampMs
    global startButtonRect
    global stopButtonRect
    global saveButtonRect
    global meditationDurationS
    global meditationDurationM
    global stopMeditationS
    global stopMeditationM
    global resetButtonRect
    global highScore

    screen.fill("white")
    
    # Position of objects on the screen
    screen.blit(backgroundImg, (0, 0))
    screen.blit(containerImg, (0.2*SCREEN_WIDTH, 0.2*SCREEN_HEIGHT))
    #startButtonPosition = (0.25*SCREEN_WIDTH, 0.75*SCREEN_HEIGHT)
    startButtonRect = screen.blit(startImg, (0.25*SCREEN_WIDTH, 0.75*SCREEN_HEIGHT))
    stopButtonRect = screen.blit(stopImg, (0.55*SCREEN_WIDTH, 0.75*SCREEN_HEIGHT))
    
    if currentState == GameState.DURING_MEDITATION:
        screen.blit(font.render(str(meditationDurationS), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(meditationDurationM), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))

    elif currentState == GameState.STOP_MEDITATION:
        screen.blit(font.render(str(stopMeditationS), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(stopMeditationM)), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        saveButtonRect = screen.blit(saveImg, (0.4*SCREEN_WIDTH, 0.6*SCREEN_HEIGHT))

    elif currentState == GameState.PRE_MEDITATION:
        screen.blit(font.render(str(0.00), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495* SCREEN_HEIGHT))
        screen.blit(font.render(str(0), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))

    elif currentState == GameState.SAVE_MEDITATION:
        screen.blit(font.render(str(stopMeditationS), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(stopMeditationM)), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        saveButtonRect = screen.blit(saveImg, (0.4*SCREEN_WIDTH, 0.6*SCREEN_HEIGHT))

    elif currentState == GameState.HIGH_SCORE:
        screen.blit(font.render(str(stopMeditationS), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(stopMeditationM)), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        resetButtonRect = screen.blit(resetImg, (0.65*SCREEN_WIDTH, 0.6*SCREEN_HEIGHT))
        screen.blit(fontText.render(str(highScore), True, DARKPINK), (0.25*SCREEN_WIDTH, 0.65*SCREEN_HEIGHT))

    pygame.display.flip()

highScore = 0.0
highScoreMins = 0
def getHighScore():
    global highScore
    with open('medsessions.csv') as f:
        for line in f: 
           line = line.strip()
           DateTimeAsList = line.split(',')
           Date = DateTimeAsList[0]
           Time = DateTimeAsList[1]
           timeList = Time.split(":")
           timeSeconds = float(timeList[1])
           timeMinutes = float(timeList[0])
           timeMinutesInSeconds = timeMinutes * 60
           timeSeconds = timeSeconds + timeMinutesInSeconds
           print(timeSeconds)
           if timeSeconds > highScore:
            highScore = timeSeconds
            highScoreMins = Time
            dateOfHighScore = Date
    output = f"High Score: {highScoreMins} Date: {dateOfHighScore}"
    return output


highScore = getHighScore()
    
while True:
    
    # Maybe input function will have the startTime & other 0s above & also the ticks (ms, s) etc below.
    # Also startButtonClicked, stopCount, 
    # So you provide this context over ?? Lul idk
    # Based on the events (Quit or mouse button down) do different things

    newState = input(pygame.event.get())

    processing(newState)

    render()
    


    

"""
    for event in pygame.event.get():     
        if event.type == pygame.QUIT:
            pygame.quit()

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mousePosition = pygame.mouse.get_pos()

            if startButtonRect.collidepoint(mousePosition) and not startButtonClicked: 
                startSeconds = seconds
                startMinutes = minutes
                pygame.mixer.Sound('vintage-button-click.mp3').play()
                startButtonClicked = True


            elif stopButtonRect.collidepoint(mousePosition) and stopCount == 0:
                stopCount = stopCount + 1
                stopSeconds = seconds
                stopMinutes = minutes

                # If the seconds goes above 60, then you start from 0 again, only updating the minutes
            elif saveButtonRect.collidepoint(mousePosition):
                if stopSeconds > 60:
                    stopSeconds = stopSeconds - 60 # 1min 70  (10 secs) --> 2min70 (10secs)
                    medSessionFile = open('read.txt', 'a')
                    medSessionFile.write(f"Time: {str(int(stopMinutes))}:{str(stopSeconds)} Date: {date.today()}\n")
                    medSessionFile.close()                    
                    
                else:
                    medSessionFile = open('read.txt', 'a')
                    medSessionFile.write(f"Time: {str(int(stopMinutes))}:{str(stopSeconds)} Date: {date.today()}\n")    
                    medSessionFile.close()
                    

    screen.fill("white")

    # The tick times, from start of program, to calculate time 
    ticks = pygame.time.get_ticks()
    seconds = ticks/1000 - startSeconds
    minutes = (ticks/1000)/60 - startMinutes




    # Only display save button when something needs to be saved
    if stopCount > 0:
        saveButtonRect = screen.blit(saveImg, (0.4*SCREEN_WIDTH, 0.6*SCREEN_HEIGHT))

    # If start button is clicked, this was meant to visually show it by making the button move, but this hasn't been worked out yet
    if startButtonClicked:
        pygame.display.update(startButtonRect)


    while seconds > 60:
        seconds = seconds - 60

    seconds = round(seconds, 2)

    # This seems like execution() code. Once all these values have been processed, it will then take those inputs to 
    # render the time to screen!! 
    if startSeconds > 0 and stopSeconds == 0: # During meditation state
        screen.blit(font.render(str(seconds), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(minutes)), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
    elif startSeconds == 0: # Before meditation state
        screen.blit(font.render(str(0.00), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495* SCREEN_HEIGHT))
        screen.blit(font.render(str(0), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))

    if startSeconds > 0 and stopSeconds > 0: # Stop Meditation
        screen.blit(font.render(str(stopSeconds), True, DARKPINK), (0.5 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))
        screen.blit(font.render(":", True, DARKPINK), (0.47 * SCREEN_WIDTH, 0.495 * SCREEN_HEIGHT))
        screen.blit(font.render(str(int(stopMinutes)), True, DARKPINK), (0.44 * SCREEN_WIDTH, 0.5 * SCREEN_HEIGHT))

    # apply the above changes to the display
    pygame.display.flip()

    clock.tick(60)
"""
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