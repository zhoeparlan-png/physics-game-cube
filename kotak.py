import pygame

# --- Inisialisasi Pygame ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simulasi Tumbukan Kotak Bersih")
clock = pygame.time.Clock()

# Warna
COLOR_BG = (20, 2, 20)
COLOR_BIG = (0, 120, 255)   # Kotak Besar (User)
COLOR_SMALL = (255, 60, 60) # Kotak Kecil (Mantul)

# --- Variabel Kotak Besar ---
big_w, big_h = 100, 100
big_x = 200
big_y = 200
big_speed = 10
big_rect = pygame.Rect(big_x, big_y, big_w, big_h)

# --- Variabel Kotak Kecil ---
small_size = 40
small_x = 500
small_y = 230
small_rect = pygame.Rect(small_x, small_y, small_size, small_size)

# Kecepatan awal kotak kecil (0 = diam di awal)
small_vx = 0
small_vy = 0
is_moving = False

# --- Game Loop ---
running = True
while running:
    # 1. Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Input Keyboard (Gerakin Kotak Besar)
    keys = pygame.key.get_pressed()
    moved_x, moved_y = 0, 0
    if keys[pygame.K_LEFT]:  moved_x = -big_speed
    if keys[pygame.K_RIGHT]: moved_x = big_speed
    if keys[pygame.K_UP]:    moved_y = -big_speed
    if keys[pygame.K_DOWN]:  moved_y = big_speed

    # Update posisi kotak besar
    big_x += moved_x
    big_y += moved_y

    # Batasi kotak besar agar tidak keluar layar
    big_x = max(0, min(WIDTH - big_w, big_x))
    big_y = max(0, min(HEIGHT - big_h, big_y))
    big_rect.topleft = (big_x, big_y)

    # 3. Update Fisika Kotak Kecil
    if is_moving:
        small_x += small_vx
        small_y += small_vy

        # Pantulan ke dinding window (Kiri / Kanan)
        if small_x <= 0:
            small_x = 0
            small_vx *= -1
        elif small_x >= WIDTH - small_size:
            small_x = WIDTH - small_size
            small_vx *= -1

        # Pantulan ke dinding window (Atas / Bawah)
        if small_y <= 0:
            small_y = 0
            small_vy *= -1
        elif small_y >= HEIGHT - small_size:
            small_y = HEIGHT - small_size
            small_vy *= -1

    small_rect.topleft = (small_x, small_y)

    # 4. Deteksi Tumbukan Presisi (Kotak Besar vs Kotak Kecil)
    if big_rect.colliderect(small_rect):
        # Tentukan kecepatan dorongan berdasarkan arah gerakan kotak besar
        # Jika kotak besar sedang diam tapi tertabrak, beri kecepatan default
        if moved_x != 0 or moved_y != 0:
            small_vx = moved_x * 1.5
            small_vy = moved_y * 1.5
        else:
            small_vx = 6
            small_vy = -6

        is_moving = True

        # Kalkulasi overlap untuk menentukan sisi mana yang ditabrak secara akurat
        overlap_left = small_rect.right - big_rect.left
        overlap_right = big_rect.right - small_rect.left
        overlap_top = small_rect.bottom - big_rect.top
        overlap_bottom = big_rect.bottom - small_rect.top

        min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

        # Resolusi posisi & pembalikan arah (Biar tidak nyangkut ke dalam)
        if min_overlap == overlap_left:
            small_x = big_rect.left - small_size
            small_vx = -abs(small_vx) # Pastikan memantul ke kiri
        elif min_overlap == overlap_right:
            small_x = big_rect.right
            small_vx = abs(small_vx)  # Pastikan memantul ke kanan
        elif min_overlap == overlap_top:
            small_y = big_rect.top - small_size
            small_vy = -abs(small_vy) # Pastikan memantul ke atas
        elif min_overlap == overlap_bottom:
            small_y = big_rect.bottom
            small_vy = abs(small_vy)  # Pastikan memantul ke bawah

        small_rect.topleft = (small_x, small_y)

    # 5. Rendering (Gambar ke Layar)
    screen.fill(COLOR_BG)

    pygame.draw.rect(screen, COLOR_BIG, big_rect)
    pygame.draw.rect(screen, COLOR_SMALL, small_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()