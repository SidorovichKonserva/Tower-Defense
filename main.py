import pygame

class sprite:
    def __init__(self, center, image):
        self.image = image
        self.rect = self.image.get_frect()
        self.rect.center = center
    def render(self, surface):
        surface.blit(self.image, self.rect)

WINDOW_SIZE = (800, 600)
MAX_FPS = 60

window = pygame.Window("Tower Defense", WINDOW_SIZE)
surface = window.get_surface()

clock = pygame.Clock()

running = True

while running:
    #Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            running = False
    #Обновление объектов

    #Отрисовка
    surface.fill("Black")
    ...
    window.flip()

    clock.tick(MAX_FPS)
    print(clock.get_fps())