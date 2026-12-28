from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def plot_comparison(results, output_path):
    """繪製三種物理模型的軌跡比較圖，並儲存 PNG。"""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    for name, (times, states, metrics) in results.items():
        position = states[:, :3]
        ax[0].plot(position[:, 0], position[:, 2], label=name)
        ax[1].plot(position[:, 0], position[:, 1], label=name)

    ax[0].set(title="Side view (x-z)", xlabel="Forward distance x (m)",
              ylabel="Height z (m)")
    ax[1].set(title="Top view (x-y)", xlabel="Forward distance x (m)",
              ylabel="Lateral displacement y (m)")

    for axis in ax:
        axis.grid(True)
        axis.legend()

    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    return fig


def plot_height_speed(times, states, output_path):
    """繪製高度與速度隨時間變化圖，並儲存 PNG。"""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

    ax[0].plot(times, states[:, 2])
    ax[0].set_ylabel("Height (m)")
    ax[0].grid(True)

    speed = np.linalg.norm(states[:, 3:6], axis=1)
    ax[1].plot(times, speed)
    ax[1].set(xlabel="Time (s)", ylabel="Speed (m/s)")
    ax[1].grid(True)

    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    return fig
