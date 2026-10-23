import pygame

pygame.init()
screen = pygame.display.set_mode((1280, 780))
clock = pygame.time.Clock()
running = True

startImg = pygame.image.load('startbutton.jpg')
stopImg = pygame.image.load('stopbutton.jpg')

class Button():
    def __init__(self, image, x, y, scale):
        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))

        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def draw(self):
        #pos = pygame.mouse.get_pos()

        screen.blit(self.image, (self.rect.x, self.rect.y))

startButton = Button(startImg, 200, 500, 0.5)
stopButton = Button(stopImg, 700, 500, 0.5)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # assign every memory pixel to purple
    screen.fill("white")


    startButton.draw()
    stopButton.draw()

    # apply the above changes to the display
    pygame.display.flip()

    clock.tick(60)

    

pygame.quit()


"""
1. make a stopwatch
 -start button
 -stop button
 -record time elapsed in seconds/minutes/hrs - timestamp
 -display time
 -save the time to a file with date
"""