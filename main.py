import pygame
from constants import *
from logger import log_state

def main():
    print("Starting Asteroids!")
    # Keep these print statements inside main as requested in earlier steps
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # This loop MUST be indented to be inside the main() function
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return # This works now because it's inside a function

        screen.fill("black")
        pygame.display.flip()

if __name__ == "__main__":
    main()

