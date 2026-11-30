import pygame

pygame.init()
width, height = 400, 400
block_size = 80
x, y = width // block_size, height // block_size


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


class Agent:
    def __init__(self, x, y, block_size):
        self.x = x
        self.y = y
        self.width = block_size
        self.height = block_size

    def move(self, dx, dy, x, y):
        new_x = self.x + dx
        new_y = self.y + dy

        if 0 <= new_x < x and 0 <= new_y < y:
            self.x = new_x
            self.y = new_y

    def draw(self, screen):
        rect = pygame.Rect(self.x * self.width,
                           self.y * self.height,
                           self.width, self.height)
        pygame.draw.rect(screen, (200, 80, 200), rect)



terminal = (4,4)


def main():
    clock = pygame.time.Clock()
    genv = GEnv(width, height, block_size)
    agent = Agent(0, 0, block_size)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_UP:
                    agent.move(0, -1, x, y)
                elif event.key == pygame.K_DOWN:
                    agent.move(0, 1, x, y)
                elif event.key == pygame.K_LEFT:
                    agent.move(-1, 0, x, y)
                elif event.key == pygame.K_RIGHT:
                    agent.move(1, 0, x, y)

            genv.draw_grid()
            agent.draw(genv.screen)
            pygame.display.flip()
            clock.tick(60)

        #using this for now
        if (agent.x, agent.y) == terminal:
            running = False

    pygame.quit()


if __name__ == '__main__':
    main()
