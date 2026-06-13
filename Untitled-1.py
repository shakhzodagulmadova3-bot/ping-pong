from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, pl_image, pl_x, pl_y, pl_speed, width, height):
        super().__init__()
        self.image = transform.scale(image.load(pl_image), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = pl_x
        self.rect.y = pl_y
        self.speedd = pl_speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def right(self):
        keys = key.get_pressed()
        if keys [K_UP] and self.rect.y > 5:
            self.rect.y -= self.speedd
        if keys [K_DOWN] and self.rect.y < 420:
            self.rect.y += self.speedd

    def left(self):
        keys = key.get_pressed()
        if keys [K_w] and self.rect.y > 5:
            self.rect.y -= self.speedd
        if keys [K_s] and self.rect.y < 420:
            self.rect.y += self.speedd
        

blue = 200, 255, 255

window = display.set_mode((600, 500))
window.fill(blue)

game = True
finish = False
clock = time.Clock()

r_right = Player("racket.png", 30, 200, 4, 50, 150)
r_left = Player("racket(2).png", 520, 200, 4, 50, 150)
ball = GameSprite("ball.png", 200, 200, 4, 50, 50)
font.init()
font = font.Font(None, 36)
lose1 = font.render("player 1 lose", True, "red")
lose2 = font.render("player 2 lose", True, "red")
speedx = 3
speedy = 3
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.fill(blue)
        r_right.right()
        r_left.left()
        r_right.reset()
        r_left.reset()
        ball.reset()
        ball.rect.x += speedx
        ball.rect.y += speedy
        if sprite.collide_rect(ball, r_right) or sprite.collide_rect(ball, r_left):
            speedx *= -1
        if ball.rect.y > 450 or ball.rect.y < 0:
            speedy *= -1
        if ball.rect.x < 0:
            finish = True
            game = False 
            window.blit(lose1,(200,200))
        if ball.rect.x > 600:
            finish = True
            game = False
            window.blit(lose2,(200,200 ))

    display.update()
    clock.tick(60)
        
            