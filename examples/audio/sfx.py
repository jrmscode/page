import math
import random
import struct

import pygame

SAMPLE_RATE = 44100


def _build_sound(samples):
    """Build a pygame Sound object from a list of float samples."""
    pcm = bytearray(len(samples) * 2)

    for i, sample in enumerate(samples):
        clamped = max(-1.0, min(1.0, sample))
        struct.pack_into("<h", pcm, i * 2, int(clamped * 32767))

    return pygame.mixer.Sound(buffer=pcm)


class CyberpunkSFX:
    """A collection of cyberpunk-style sound effects for the game."""

    def __init__(self):
        # Asegura que el mixer esté listo (compatible con Pygbag/WebAudio)
        if not pygame.mixer.get_init():
            pygame.mixer.init(frequency=SAMPLE_RATE, size=-16, channels=1, buffer=512)

        unlock_samples = []
        duration = 0.01

        for i in range(int(SAMPLE_RATE * duration)):  # 10 ms
            t = i / SAMPLE_RATE
            envelope = 1.0 - t / duration
            unlock_samples.append(math.sin(2 * math.pi * 440 * t) * envelope * 0.04)

        self._unlock_sound = _build_sound(unlock_samples)
        self._audio_unlocked = False

        # Variaciones sutiles para el movimiento (evita sonido repetitivo)
        self.move_variants = [
            self._gen_move(pitch_shift=0.95),
            self._gen_move(pitch_shift=1.00),
            self._gen_move(pitch_shift=1.05),
        ]

        self.pickup = self._gen_pickup()
        self.level_up = self._gen_level_up()
        self.pause_on = self._gen_pause(opening=True)
        self.pause_off = self._gen_pause(opening=False)
        self.game_over = self._gen_game_over()

    def play_move(self):
        random.choice(self.move_variants).play()

    def unlock(self):
        if not self._audio_unlocked:
            self._unlock_sound.play()
            self._audio_unlocked = True

    # 1. MOVIMIENTO: Clic mecánico / pulso eléctrico muy sutil
    def _gen_move(self, pitch_shift=1.0):
        duration = 0.045
        total = int(SAMPLE_RATE * duration)
        samples = []
        phase = 0.0

        for i in range(total):
            t = i / (total - 1)
            frequency = (620 - 260 * t) * pitch_shift
            phase += (2 * math.pi * frequency) / SAMPLE_RATE

            # Ataque rápido y caída suave.
            attack = min(1.0, t * 80)
            envelope = attack * (1.0 - t) ** 2

            # Tono redondeado con un armónico muy leve.
            tone = 0.88 * math.sin(phase) + 0.12 * math.sin(2 * phase)
            samples.append(tone * envelope * 0.14)

        return _build_sound(samples)

    # 2. RECOGER ÍTEM: Relé mecánico + descarga rápida de datos
    def _gen_pickup(self):
        duration = 0.18
        total = int(SAMPLE_RATE * duration)
        samples = []
        phase = 0.0
        for i in range(total):
            t = i / total
            # Golpe inicial de relé (0.0 a 0.18) seguido de arpegio ascendente
            if t < 0.18:
                freq = 160
                noise = random.uniform(-0.5, 0.5)
            elif t < 0.45:
                freq = 540
                noise = 0.0
            elif t < 0.72:
                freq = 810
                noise = 0.0
            else:
                freq = 1220
                noise = 0.0

            phase += (2 * math.pi * freq) / SAMPLE_RATE
            saw = 2.0 * ((phase / (2 * math.pi)) % 1.0) - 1.0
            env = (1.0 - t) ** 1.2
            samples.append((saw * 0.6 + noise * 0.4) * env * 0.28)
        return _build_sound(samples)

    # 3. SUBIDA DE NIVEL: Secuencia de sincronización de sistema
    def _gen_level_up(self):
        duration = 0.45
        total = int(SAMPLE_RATE * duration)
        notes = [440, 554.37, 659.25, 880, 1108.73]  # Acorde A mayor tecnológico
        samples = []
        phase = 0.0
        for i in range(total):
            t = i / total
            note_idx = min(int(t * len(notes)), len(notes) - 1)
            freq = notes[note_idx]
            phase += (2 * math.pi * freq) / SAMPLE_RATE
            square = 1.0 if math.sin(phase) >= 0 else -1.0
            # Envolvente con pulso por cada nota
            local_t = (t * len(notes)) % 1.0
            env = (1.0 - local_t * 0.4) * (1.0 - t * 0.7)
            samples.append(square * env * 0.22)
        return _build_sound(samples)

    # 4. PAUSA: Interfaz holográfica (dos tonos rápidos invertidos según estado)
    def _gen_pause(self, opening=True):
        duration = 0.12
        total = int(SAMPLE_RATE * duration)
        samples = []
        phase = 0.0
        f1, f2 = (680, 420) if opening else (420, 680)
        for i in range(total):
            t = i / total
            freq = f1 if t < 0.5 else f2
            phase += (2 * math.pi * freq) / SAMPLE_RATE
            sine = math.sin(phase)
            env = 1.0 - (t % 0.5) * 1.5
            samples.append(sine * max(0.0, env) * 0.25)
        return _build_sound(samples)

    # 5. GAME OVER: Cortocircuito eléctrico, chispas y caída de energía
    def _gen_game_over(self):
        duration = 0.75
        total = int(SAMPLE_RATE * duration)
        samples = []
        phase = 0.0
        for i in range(total):
            t = i / total
            # Caída de voltaje con fluctuaciones erráticas
            jitter = random.uniform(-45, 45) if t < 0.5 else 0
            freq = max(35.0, (240 * ((1.0 - t) ** 1.6)) + jitter)
            phase += (2 * math.pi * freq) / SAMPLE_RATE

            saw = 2.0 * ((phase / (2 * math.pi)) % 1.0) - 1.0
            # Chispazos intermitentes de estática en la primera mitad
            spark = (
                random.uniform(-1.0, 1.0)
                if (t < 0.45 and random.random() < 0.35)
                else 0.0
            )
            env = (1.0 - t) ** 1.1
            samples.append((saw * 0.55 + spark * 0.65) * env * 0.35)
        return _build_sound(samples)
