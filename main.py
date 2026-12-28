import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt

from simulation import PitchParameters, simulate, summarize
from visualization import plot_comparison, plot_height_speed


def ask(prompt, default):
    value = input(f"{prompt} [{default}]: ").strip()
    return default if not value else float(value)


def main():
    parser = argparse.ArgumentParser(description="Baseball pitch trajectory simulator")
    parser.add_argument("--demo", action="store_true", help="run with default values")
    parser.add_argument("--output", default="outputs",
                        help="folder for saved charts and CSV")
    parser.add_argument("--no-show", action="store_true",
                        help="save charts without opening chart windows")
    args = parser.parse_args()

    parameters = PitchParameters()
    if not args.demo:
        print("輸入條件，直接按 Enter 使用預設值。")
        parameters.speed = ask("初始速度 (m/s)", parameters.speed)
        parameters.launch_angle_deg = ask(
            "投球仰角 (deg；向下為負)", parameters.launch_angle_deg
        )
        parameters.initial_height = ask("初始高度 (m)", parameters.initial_height)
        parameters.spin_rpm = ask("旋轉速度 (rpm)", parameters.spin_rpm)

    cases = {
        "Gravity only": (False, False),
        "Gravity + drag": (True, False),
        "Gravity + drag + spin": (True, True),
    }

    results = {}
    for name, (include_drag, include_magnus) in cases.items():
        times, states = simulate(parameters, include_drag, include_magnus)
        results[name] = (times, states, summarize(times, states))

    output_folder = Path(args.output)
    output_folder.mkdir(parents=True, exist_ok=True)

    # 先儲存兩張圖，再一次顯示所有圖表。
    plot_comparison(results, output_folder / "trajectory_comparison.png")
    times, states, _ = results["Gravity + drag + spin"]
    plot_height_speed(times, states, output_folder / "height_speed.png")

    with (output_folder / "summary.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.writer(file)
        writer.writerow([
            "Case", "Flight time (s)", "Horizontal displacement (m)",
            "Lateral displacement (m)", "Maximum height (m)",
            "Final speed (m/s)", "Landing x (m)", "Landing y (m)"
        ])
        for name, (_, _, metrics) in results.items():
            writer.writerow([name, *metrics.values()])

    for name, (_, _, metrics) in results.items():
        print("\n" + name)
        for key, value in metrics.items():
            print(f"  {key}: {value:.4f}")

    print(f"\n圖表與數據已儲存至：{output_folder.resolve()}")

    if args.no_show:
        print("已使用 --no-show：只儲存圖表，不開啟視窗。")
        plt.close("all")
    else:
        print("圖表視窗已開啟；查看完畢後關閉視窗即可結束程式。")
        plt.show()


if __name__ == "__main__":
    main()
