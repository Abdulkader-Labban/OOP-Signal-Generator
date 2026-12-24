"""Plot one example of each signal and save the figure beside this file."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from signal_models import Sine, Square


def main(show=True):
    sample_rate = 1000 # Samples per second.
    duration = 1.0  # Seconds.
    t = np.arange(int(sample_rate * duration)) / sample_rate

    signals = [Sine(amplitude=1.0, frequency=5.0),Square(amplitude=1.0, frequency=5.0),]

    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)

    for ax, signal in zip(axes, signals):
        values = signal.generate(t)
        label = type(signal).__name__
        if isinstance(signal, Square):
            ax.step(t, values, where="post", color= "#d66b28")
        else:
            ax.plot(t, values, color="#1565a5")
        ax.set_title(
            f"{label}: amplitude = {signal.amplitude:g}, "
            f"frequency = {signal.frequency:g} Hz"
        )
        ax.set_ylabel("Amplitude")
        limit = max(1.0, signal.amplitude) * 1.3
        ax.set_ylim(-limit, limit)
        ax.grid(True, alpha=0.4)

    axes[-1].set_xlabel("Time (seconds)")
    fig.suptitle("Abdulkader's role  - Basic Signal Generators")
    fig.tight_layout()

    output_path = Path(__file__).with_name("signals.png")
    fig.savefig(output_path, dpi=160)
    print(f"Saved plot: {output_path}")
    if show:
        plt.show()
    plt.close(fig)
if __name__ == "__main__":
    main()

