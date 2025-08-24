from pygame import *
import sounddevice as sd
from pygame.time import Clock

fs = 44100
chunk = 1024
width, height = 800, 400

init()
screen = display.set_mode((width, height))
display.set_caption("Live Audio (Mic)")
clock = Clock()

data = [0.0] * chunk

def audio_callback(indata, frames, time_info, status):
    global data
    if status:
        print(status)
    data = [sample * (height // 2) for sample in indata[:, 0].tolist()]

stream = sd.InputStream(
    callback=audio_callback,
    channels=1,
    samplerate=fs,
    blocksize=chunk,
    dtype='float32'
)
stream.start()

running = True
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

    screen.fill((0, 0, 0))

    # Готуємо список точок для малювання хвилі
    points = []
    for i, sample in enumerate(data):
        x = int(i * width / chunk)         # Позиція X для точки
        y = int(height / 2 + sample)       # Позиція Y для точки
        points.append((x, y))              # Додаємо точку в список

    # Малюємо лінію по точках, якщо їх більше однієї
    if len(points) > 1:
        draw.lines(screen, color=(0, 255, 0), closed=False, points=points, width=2)

    display.update()
    clock.tick(60)

stream.stop()
quit()
