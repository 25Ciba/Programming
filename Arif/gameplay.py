import pygame as pg
import sys

pg.init()

WIDTH, HEIGHT = 1280, 720
TITLE = "PLAY"
GROUND_Y = 522

win = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption(TITLE)
clock = pg.time.Clock()

background = pg.image.load("Arif/backgroundgameplay2.png.jpg")
background = pg.transform.scale(background, (WIDTH, HEIGHT))


class Player:
    def __init__(self, x, y):
        self.rect = pg.Rect(x, y, 32, 32)
        self.x = int(x)
        self.y = int(y)
        self.colour = (250, 120, 60)

        self.velX = 0
        self.velY = 0
        self.speed = 4
        self.gravity = 0.8
        self.jump_power = -15
        self.on_ground = False

        self.health = 3
        self.invincible = 0
        self.facing = 1
        self.attacking = 0
        self.attack_cooldown = 0
        self.player_pos = pg.Vector2(x, y)

    ###

    def draw(self, win, camera_x):
        pg.draw.rect(win, self.colour, (self.rect.x - camera_x, self.rect.y, 32, 32))

    #

    def Keybinds(self, dt):

        keys = pg.key.get_pressed()

        self.velX = 0

        if keys[pg.K_LEFT] or keys[pg.K_a]:
            self.velX = -self.speed
        if keys[pg.K_RIGHT] or keys[pg.K_d]:
            self.velX = self.speed

        if keys[pg.K_UP] or keys[pg.K_w]:
            if self.on_ground:
                self.velY = self.jump_power
                self.on_ground = False

        if self.velX > 0:
            self.facing = 1
        elif self.velX < 0:
            self.facing = -1

    #

    def update(self, dt):

        self.velY = min(self.velY + self.gravity, 15)
        self.x += self.velX
        self.y += self.velY

        if self.y + 32 >= GROUND_Y:
            self.y = GROUND_Y - 32
            self.velY = 0
            self.on_ground = True

        self.player_pos.update(self.x, self.y)
        self.rect = pg.Rect(int(self.x), int(self.y), 32, 32)

    #

    def start_attack(self):
        if self.attack_cooldown == 0:
            self.attacking = 10
            self.attack_cooldown = 30

    #

    def attack_rect(self):
        if self.facing == 1:
            return pg.Rect(self.rect.right, self.rect.y, 40, 32)
        return pg.Rect(self.rect.left - 40, self.rect.y, 40, 32)

#=================

class Enemy:

    def __init__(self, x, y):

        self.x = x
        self.y = y
        self.velY = 0
        self.speed = 2
        self.gravity = 0.8
        self.colour = (200, 30, 30)
        self.rect = pg.Rect(x, y, 32, 32)
        self.health = 3
        self.hurt = 0

    ###

    def update(self, player):
        if player.x < self.x - 2:
            self.x -= self.speed
        elif player.x > self.x + 2:
            self.x += self.speed
        self.velY += self.gravity
        self.y += self.velY
        if self.y + 32 >= GROUND_Y:
            self.y = GROUND_Y - 32
            self.velY = 0
        self.rect = pg.Rect(int(self.x), int(self.y), 32, 32)

    #

    def draw(self, win, camera_x):
        pg.draw.rect(win, self.colour, (self.rect.x - camera_x, self.rect.y, 32, 32))

#================

player = Player(200, 490)
enemy = Enemy(900, 490)
camera_x = 0
running = True

while running:

    dt = clock.tick(60) / 1000

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_SPACE:
                player.start_attack()

    # Instantiating the objects
    player.Keybinds(dt)
    player.update(dt)
    enemy.update(player)

    # Player collision + health + attack things
    if player.rect.colliderect(enemy.rect) and player.invincible == 0:
        player.health -= 1
        player.invincible = 60
        print("health:", player.health)

        if player.health <= 0:
            print("GAME OVER")
            pg.quit()

    if player.invincible > 0:
        player.invincible -= 1
    if player.attacking > 0:
        player.attacking -= 1
    if player.attack_cooldown > 0:
        player.attack_cooldown -= 1

    # Camera Things
    camera_x = int(player.x) - WIDTH // 2 + 16
    if camera_x < 0:
        camera_x = 0

    # Background blit
    bg_x = -(camera_x % WIDTH)
    win.blit(background, (bg_x, 0))
    win.blit(background, (bg_x + WIDTH, 0))

    # Render player and enemy
    player.draw(win, camera_x)
    enemy.draw(win, camera_x)

    #Draw Health bar
    for i in range(player.health):
        pg.draw.rect(win, (255, 0, 0), (20 + i * 40, 20, 30, 30))

    pg.display.flip()
pg.quit()
sys.exit()