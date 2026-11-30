import sys

import pygame

pygame.font.init()
clock = pygame.time.Clock()
width, height = 400, 400
block_size = 80


# agent_width, agent_height = width // block_size, height // block_size
class GEnv:
    def __init__(self, width, height, block_size):
        self.width = width
        self.height = height
        self.block_size = block_size
        self.screen = pygame.display.set_mode((width, height))
        rect = pygame.Rect(0, 0, self.width, self.height)
        pygame.draw.rect(self.screen, (200, 255, 200), rect)

    def draw_grid(self):
        self.screen.fill((0, 0, 0))
        for x in range(0, self.width, self.block_size):
            for y in range(0, self.height, self.block_size):
                rect = pygame.Rect(x, y, self.block_size, self.block_size)
                pygame.draw.rect(self.screen, (200, 200, 200), rect, 1)
        pygame.display.flip()


class Agent:
    def __init__(self, x, y, agent_width, agent_height):
        self.x, self.y = x, y
        self.width, self.height = agent_width, agent_height
        self.agent = pygame.Rect(x, y, self.width, self.height)


game_active = True
game_over = False
genv = GEnv(width, height, block_size)


def main():
    while True:
        genv.draw_grid()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()


if __name__ == '__main__':
    main()
