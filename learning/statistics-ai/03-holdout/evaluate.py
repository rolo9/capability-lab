"""Evaluate two frozen predictions on the synthetic exercise measurements."""

MEASUREMENTS = [(20, -1), (30, 2), (35, 0), (40, 1)]


def print_errors(label, measurements):
    average_error = sum(actual ** 2 for _, actual in measurements)
    line_error = sum(
        (actual - 0.20 * (temperature - 25)) ** 2
        for temperature, actual in measurements
    )
    print(f"{label}: 平均 {average_error:g} g²、直線 {line_error:g} g²")


if __name__ == "__main__":
    in_range = [(temperature, actual) for temperature, actual in MEASUREMENTS
                if 20 <= temperature <= 30]
    outside_range = [(temperature, actual) for temperature, actual in MEASUREMENTS
                     if not 20 <= temperature <= 30]
    print_errors("学習範囲内", in_range)
    print_errors("学習範囲外", outside_range)
