import sys
import pygame

print("Hello World")
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Physics Simulation")
clock = pygame.time.Clock()

class Particle:
    def __init__(self, x, y, r, grav):
        self.x = x
        self.y = y
        self.r = r
        self.grav = grav
        self.vy = 0
        self.pos = (self.x,self.y)
        self.dragged = False

    def draw(self):
        pygame.draw.circle(screen, (0, 0, 0), self.pos, int(self.r))

    def gravity(self):
        ground_y = 600 - self.r

        if self.y < ground_y:
            self.vy += self.grav
            self.y += self.vy
            self.pos = (self.x, self.y)
        else:
            self.y = ground_y
            self.vy = 0
            self.pos = (self.x, self.y)
    def dragged(self):
        if self.dragged:
            self.pos = pygame.mouse.get_pos()


Ball = Particle(50, 50, 20, 1)
Ball2 = Particle(150,50,20,1)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.fill((255, 255, 255))
    Ball.gravity()
    Ball.draw()
    Ball2.draw()
    Ball2.gravity()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()