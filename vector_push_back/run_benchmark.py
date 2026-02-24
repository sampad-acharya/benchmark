#!/bin/sh
'''exec' "$(command -v python3 || command -v python2 || command -v python)" "$0" "$@" || {
    echo "Error: No suitable Python interpreter found (tried python3, python2, python)" >&2
    exit 1
}
'''

import subprocess
import statistics

# Executables
WITHOUT = "./test_without_reserve"
WITH = "./test_with_reserve"

TEST_SIZES = [100, 100000, 100000000]
REPEAT = 5

results = []   # store rows for final table

def print_aligned_table(results):
    headers = ["Vector Size", "Scenario", "Max Runtime", "Min Runtime", "Avg Runtime", "Avg Speedup"]
    rows = []

    for r in results:
        rows.append([
            str(r["size"]),
            "Without reserve",
            r["max_without"],
            r["min_without"],
            r["avg_without"],
            "—"
        ])
        rows.append([
            "",
            "With reserve",
            r["max_with"],
            r["min_with"],
            r["avg_with"],
            r["improvement"] + "×"
        ])

    # compute column widths
    col_widths = [max(len(str(row[i])) for row in ([headers] + rows)) for i in range(len(headers))]

    def fmt_row(row):
        return "| " + " | ".join(row[i].ljust(col_widths[i]) for i in range(len(row))) + " |"

    print("\n=== Aligned Table Output (Measured in seconds) ===\n")
    print(fmt_row(headers))
    print("|-" + "-|-".join("-" * col_widths[i] for i in range(len(headers))) + "-|")

    for row in rows:
        print(fmt_row(row))


def run_test(executable, size):
    result = subprocess.run([executable, str(size)], capture_output=True, text=True)
    return float(result.stdout.strip())


def fmt(x):
    """Format numbers nicely for tables."""
    return f"{x:.9g}"


def main():
    for size in TEST_SIZES:
        without_times = [run_test(WITHOUT, size) for _ in range(REPEAT)]
        with_times = [run_test(WITH, size) for _ in range(REPEAT)]

        avg_without = statistics.mean(without_times)
        avg_with = statistics.mean(with_times)
        improvement = avg_without / avg_with

        # Print normal verbose output
        print(f"For Vector size {size}:")
        print(f"Without Reserve:\n Max runtime: {fmt(max(without_times))}, "
              f"Min runtime {fmt(min(without_times))}, Average runtime {fmt(avg_without)}")
        print(f"With Reserve:\n Max runtime: {fmt(max(with_times))}, "
              f"Min runtime {fmt(min(with_times))}, Average runtime {fmt(avg_with)}")
        print(f"Average runtime improvement with reserve(): {improvement}x\n")

        # Store for table
        results.append({
            "size": size,
            "max_without": fmt(max(without_times)),
            "min_without": fmt(min(without_times)),
            "avg_without": fmt(avg_without),
            "max_with": fmt(max(with_times)),
            "min_with": fmt(min(with_times)),
            "avg_with": fmt(avg_with),
            "improvement": f"{improvement:.2f}"
        })

    print_aligned_table(results)
    print("\n\n")

if __name__ == "__main__":
    main()
