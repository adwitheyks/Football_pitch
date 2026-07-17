import pygame

HEIGHT = 800
WIDTH = 800
GREEN = (0,100,0)
WHITE = (255,255,255)
screen = pygame.display.set_mode((WIDTH,HEIGHT))

pygame.draw.rect(screen,GREEN,(0,200,800,400))
pygame.draw.line(screen, WHITE, (25,225), (775,225), 5)
pygame.draw.line(screen,WHITE, (775,225), (775,575), 5)
pygame.draw.line(screen,WHITE, (775,575), (25,575), 5)
pygame.draw.line(screen,WHITE, (25,575), (25,225), 5)
pygame.draw.circle(screen,WHITE,(400,400),50)
pygame.draw.circle(screen,GREEN,(400,400),45)
pygame.draw.line(screen,WHITE, (400,225), (400,575), 5)
pygame.draw.circle(screen,WHITE, (400,400),5)
pygame.draw.circle(screen,WHITE,(125,400),75)
pygame.draw.circle(screen,GREEN,(125,400),70)
pygame.draw.rect(screen,GREEN,(25,275,150,250))
pygame.draw.line(screen,WHITE, (25,575), (25,225), 5)
pygame.draw.line(screen,WHITE, (25,275), (175,275), 5)
pygame.draw.line(screen,WHITE, (175,275), (175,525), 5)
pygame.draw.line(screen,WHITE, (175,525), (25,525), 5)
pygame.draw.line(screen,WHITE, (25,340), (75,340),5)
pygame.draw.line(screen,WHITE, (75,340), (75,460), 5)
pygame.draw.line(screen,WHITE, (75,460), (25,460), 5)
pygame.draw.circle(screen,WHITE,(125,400),5)
pygame.draw.line(screen,WHITE,(25,375), (12.5,375), 5)
pygame.draw.line(screen,WHITE,(12.5,375), (12.5,425), 5)
pygame.draw.line(screen,WHITE,(12.5,425), (25,425), 5)


pygame.draw.circle(screen,WHITE,(675,400),75)
pygame.draw.circle(screen,GREEN,(675,400),70)
pygame.draw.rect(screen,GREEN,(625,275,150,250))
pygame.draw.line(screen,WHITE, (775,225), (775,575), 5)
pygame.draw.line(screen,WHITE, (775,275), (625,275), 5)
pygame.draw.line(screen,WHITE, (625,275), (625,525), 5)
pygame.draw.line(screen,WHITE, (625,525), (775,525), 5)
pygame.draw.line(screen,WHITE, (775,340), (725,340),5)
pygame.draw.line(screen,WHITE, (725,340), (725,460), 5)
pygame.draw.line(screen,WHITE, (725,460), (775,460), 5)
pygame.draw.circle(screen,WHITE,(675,400),5)
pygame.draw.line(screen,WHITE,(775,375), (787.5,375), 5)
pygame.draw.line(screen,WHITE,(787.5,375), (787.5,425), 5)
pygame.draw.line(screen,WHITE,(787.5,425), (775,425), 5)



pygame.display.flip()
pygame.time.wait(3000)
