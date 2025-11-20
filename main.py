import pygame
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player



def main():
	pygame.init()

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	dt = 0

	shots = pygame.sprite.Group()

	asteroids = pygame.sprite.Group()

	updatable = pygame.sprite.Group()

	drawable = pygame.sprite.Group()

	Asteroid.containers = (asteroids, updatable, drawable)

	Player.containers = (updatable, drawable)

	AsteroidField.containers = (updatable)

	Shot.containers = (shots, updatable, drawable)

	asteroidfield = AsteroidField()

	my_player = Player((SCREEN_WIDTH/2), (SCREEN_HEIGHT/2))

	clock = pygame.time.Clock()



	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")

	print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")

	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		updatable.update(dt)
		for item in drawable:
			item.draw(screen)
		my_player.update(dt)
		for asteroid in asteroids:
			if asteroid.collides_with(my_player) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for shot in shots:
				if asteroid.collides_with(shot):
					log_event("asteroid_shot")
					shot.kill()
					asteroid.split()
		pygame.display.flip()
		dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()

