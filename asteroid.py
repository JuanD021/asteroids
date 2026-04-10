import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
  def __init__(self, x, y, radius):
    super().__init__(x, y, radius)
    
  def draw(self, screen):
    pygame.draw.circle(
      surface=screen,
      color="white",
      center=self.position,
      radius=self.radius,
      width=LINE_WIDTH
    )
    
  def update(self, dt):
    self.position += (self.velocity * dt)
    
  def split(self):
    self.kill()
    if self.radius <= ASTEROID_MIN_RADIUS:
      return
    
    log_event("asteroid_split")
    random_direction = random.uniform(20, 50)
    asteroid_one_movement = self.velocity.rotate(random_direction)
    asteroid_two_movement = self.velocity.rotate(random_direction * (-1))
    new_radius = self.radius - ASTEROID_MIN_RADIUS
    
    asteroid_one = Asteroid(x=self.position.x, y=self.position.y, radius=new_radius)
    asteroid_two = Asteroid(x=self.position.x, y=self.position.y, radius=new_radius)
    asteroid_one.velocity = asteroid_one_movement * 1.2
    asteroid_two.velocity = asteroid_two_movement * 1.2