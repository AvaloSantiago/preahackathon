import pygame
import sys
import random

# Inicialización
pygame.init()

# Pantalla
ANCHO = 800
ALTO = 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Evita el Monóxido de Carbono")

# Colores
BLANCO = (255, 255, 255)

# Cargar imágenes
fondo = pygame.image.load("Fondo.fabrica.jpg")
jugador_img = pygame.image.load("persona.genial.webp")
objeto_img = pygame.image.load("nube.gris.jpg")

# Escalado
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))
jugador_img = pygame.transform.scale(jugador_img, (80, 80))
objeto_img = pygame.transform.scale(objeto_img, (60, 60))

# Rectángulos
jugador = jugador_img.get_rect()
jugador.x = 100
jugador.y = ALTO - 120

objeto = objeto_img.get_rect()
objeto.x = ANCHO
objeto.y = ALTO - 100

# Variables de juego
velocidad_objeto = 7
gravedad = 1
salto = -18
velocidad_y = 0
en_suelo = True
puntuacion = 0

# Fuente
fuente = pygame.font.SysFont("arial", 32)

# Reloj
clock = pygame.time.Clock()

# Sonidos opcionales (si querés)
# pygame.mixer.init()
# salto_sonido = pygame.mixer.Sound("salto.wav")

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movimiento del jugador (salto)
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_SPACE] and en_suelo:
        velocidad_y = salto
        en_suelo = False
        # salto_sonido.play()

    # Aplicar gravedad
    velocidad_y += gravedad
    jugador.y += velocidad_y

    # Límite del suelo
    if jugador.y >= ALTO - 120:
        jugador.y = ALTO - 120
        velocidad_y = 0
        en_suelo = True

    # Movimiento del objeto
    objeto.x -= velocidad_objeto
    if objeto.x < -60:
        objeto.x = ANCHO + random.randint(300, 600)
        puntuacion += 1

    # Colisión
    if jugador.colliderect(objeto):
        texto = fuente.render("¡Has inhalado monóxido! Fin del juego.", True, (255, 0, 0))
        pantalla.blit(texto, (150, 150))
        pygame.display.flip()
        pygame.time.wait(2000)
        pygame.quit()
        sys.exit()

    # Dibujar fondo y elementos
    pantalla.blit(fondo, (0, 0))
    pantalla.blit(jugador_img, jugador)
    pantalla.blit(objeto_img, objeto)

    # Puntaje
    texto = fuente.render(f"Puntaje: {puntuacion}", True, BLANCO)
    pantalla.blit(texto, (10, 10))

    pygame.display.flip()
    clock.tick(30)
