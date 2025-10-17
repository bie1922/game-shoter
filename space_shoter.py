import pygame
import random
import sys

# Inisialisasi pygame
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚀 Space Shooter - Python Game")

# Warna
WHITE = (255, 255, 255)
RED = (255, 60, 60)
GREEN = (0, 255, 100)
BLUE = (100, 100, 255)
BLACK = (0, 0, 0)

# Font
font = pygame.font.SysFont("consolas", 20)
big_font = pygame.font.SysFont("consolas", 48)

# Clock
clock = pygame.time.Clock()
FPS = 60

# --- Pemain (Pesawat) ---
player_img = pygame.Surface((50, 40))
player_img.fill(BLUE)
player_rect = player_img.get_rect(center=(WIDTH//2, HEIGHT - 80))
player_speed = 6

# --- Peluru ---
bullet_img = pygame.Surface((5, 15))
bullet_img.fill(WHITE)
bullets = []
bullet_speed = -8
shoot_cooldown = 300  # ms
last_shot = pygame.time.get_ticks()

# --- Musuh ---
enemy_img = pygame.Surface((40, 30))
enemy_img.fill(RED)
enemies = []
enemy_speed = 3
spawn_delay = 700  # ms
last_spawn = pygame.time.get_ticks()

# --- Skor & Nyawa ---
score = 0
lives = 3
game_over = False

def reset_game():
    global bullets, enemies, score, lives, game_over, last_spawn, last_shot
    bullets = []
    enemies = []
    score = 0
    lives = 3
    game_over = False
    last_spawn = pygame.time.get_ticks()
    last_shot = pygame.time.get_ticks()
    player_rect.center = (WIDTH//2, HEIGHT - 80)

# --- Loop Utama ---
def main():
    global last_shot, last_spawn, game_over, score, lives

    running = True
    while running:
        clock.tick(FPS)
        screen.fill(BLACK)

        # Event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_game()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

        keys = pygame.key.get_pressed()
        if not game_over:
            if keys[pygame.K_LEFT] and player_rect.left > 0:
                player_rect.x -= player_speed
            if keys[pygame.K_RIGHT] and player_rect.right < WIDTH:
                player_rect.x += player_speed

            # Menembak
            now = pygame.time.get_ticks()
            if keys[pygame.K_SPACE] and now - last_shot > shoot_cooldown:
                bullet_rect = bullet_img.get_rect(center=(player_rect.centerx, player_rect.top))
                bullets.append(bullet_rect)
                last_shot = now

        # Update peluru
        for bullet in bullets[:]:
            bullet.y += bullet_speed
            if bullet.bottom < 0:
                bullets.remove(bullet)

        # Spawn musuh
        now = pygame.time.get_ticks()
        if now - last_spawn > spawn_delay and not game_over:
            enemy_rect = enemy_img.get_rect(center=(random.randint(30, WIDTH - 30), -20))
            enemies.append(enemy_rect)
            last_spawn = now

        # Update musuh
        for enemy in enemies[:]:
            enemy.y += enemy_speed
            if enemy.top > HEIGHT:
                enemies.remove(enemy)
                lives -= 1
                if lives <= 0:
                    game_over = True

        # Deteksi tabrakan
        for enemy in enemies[:]:
            for bullet in bullets[:]:
                if enemy.colliderect(bullet):
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 10
                    break

        # Cek tabrakan pesawat
        for enemy in enemies[:]:
            if enemy.colliderect(player_rect):
                enemies.remove(enemy)
                lives -= 1
                if lives <= 0:
                    game_over = True

        # --- Gambar ke layar ---
        screen.blit(player_img, player_rect)

        for bullet in bullets:
            screen.blit(bullet_img, bullet)

        for enemy in enemies:
            screen.blit(enemy_img, enemy)

        score_text = font.render(f"Score: {score}", True, WHITE)
        lives_text = font.render(f"Lives: {lives}", True, WHITE)
        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (WIDTH - 100, 10))

        # Game Over
        if game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            go_text = big_font.render("GAME OVER", True, WHITE)
            sub_text = font.render("Tekan R untuk Restart | Q untuk Keluar", True, WHITE)
            score_text = font.render(f"Skor akhir: {score}", True, WHITE)
            screen.blit(go_text, ((WIDTH - go_text.get_width()) // 2, HEIGHT // 2 - 80))
            screen.blit(score_text, ((WIDTH - score_text.get_width()) // 2, HEIGHT // 2))
            screen.blit(sub_text, ((WIDTH - sub_text.get_width()) // 2, HEIGHT // 2 + 40))

        pygame.display.flip()

if __name__ == "__main__":
    main()
