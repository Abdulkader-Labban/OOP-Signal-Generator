"""My role: a shared interface and two basic signal generators."""

from abc import ABC, abstractmethod

import numpy as np


class Signal(ABC):
    """Base class: amplitude, frequency in Hz, and phase in radians."""

    def __init__(self, amplitude=1.0, frequency=5.0, phase=0.0):
        if not np.isfinite(amplitude) or amplitude < 0:
            raise ValueError("Amplitude must be finite and non-negative.")
        if not np.isfinite(frequency) or frequency <= 0:
            raise ValueError("Frequency must be finite and positive.")
        if not np.isfinite(phase):
            raise ValueError("Phase must be finite.")

        self.amplitude = amplitude
        self.frequency = frequency
        self.phase = phase

    @abstractmethod
    def generate(self, t):
        """Return one amplitude value per time point in t (seconds)."""
        pass


class Sine(Signal):
    ""      "A sinusoidal signal: A * sin(2 * pi * f * t + phase)."""

    def generate(self, t):
        t = np.asarray(t, dtype=float)
        angle = 2 * np.pi * self.frequency * t + self.phase
        return self.amplitude * np.sin(angle)


class Square(Signal):
    """An ideal square wave with a 50% duty cycle."""

    def generate(self, t):
        t = np.asarray(t, dtype=float)
        angle = 2 * np.pi * self.frequency * t + self.phase
        return np.where(np.sin(angle) >= 0, self.amplitude, -self.amplitude)
