import pygame
import sys

pygame.init()  # Initialize Pygame

screen = pygame.display.set_mode((800, 600))  # membuat jendela dengan ukuran 800x600
pygame.display.set_caption("game seerhana")  # Set judul jendela

putih = (255, 255, 255)
merah = (255, 0, 0)
biru = (0, 0, 255)

x = 50 
y = 50
lebar = 50
tinggi = 50 
kecepatan = 5

def main():
    global x, y, lebar, tinggi, kecepatan; # Menggunakan variabel global untuk posisi persegi

    running = True
    while running:
        pygame.time.delay(30)  # Delay untuk mengontrol kecepatan frame
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            x -= kecepatan
        if keys[pygame.K_RIGHT]:
            x += kecepatan      
        if keys[pygame.K_UP]:
            y -= kecepatan
        if keys[pygame.K_DOWN]:
            y += kecepatan

        screen.fill(putih)  # Mengisi layar dengan warna putih
        
        pygame.draw.rect(screen, merah, (x, y, lebar, tinggi))  # Menggambar persegi merah



        pygame.display.update()


    pygame.quit()  # Keluar dari Pygame
    sys.exit()  # Keluar dari program     


main()

# tugas 1
#buatkn game  menggunakan pygame sederhana 2d(temanya bebas). penilaian dilihat dari seberapa bagus game yg dibuat
#deadline sabtu,harus respon
#tugas 2
#dari game yg dibuat,buatkan deskripsi dan cara kerja gamenya. jngn terlalu kompleks dan jnagn buat seperti laporan
#deadline sabtu, respon dngn gamenya,penilaian  dari cara penjelasannya.

#python pygame-lab.py