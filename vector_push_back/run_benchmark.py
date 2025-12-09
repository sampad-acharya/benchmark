#!/bin/sh
'''exec' "$(command -v python3 || command -v python2 || command -v python)" "$0" "$@" || {
    echo "Error: No suitable Python interpreter found (tried python3, python2, python)" >&2
    exit 1
}
'''

import subprocess

# Executables (make sure you compiled them first!)
without_reserve_exec = "./test_without_reserve"
with_reserve_exec = "./test_with_reserve"

# Different test sizes
test_sizes = [1, 100, 100000, 100000000]
repeat_number = 5

def run_test(executable, size):
    #print(f"\nRunning {executable} with {size} elements...")
    result = subprocess.run([executable, str(size)], capture_output=True, text=True)
    #print(result.stdout)
    if result.stdout:
        return float(result.stdout)

    if result.stderr:
        print("Errors:", result.stderr)
    return 0

def main():
    for size in test_sizes:
        print("For Vector size {}:".format(size))
        without_reserve_runtime = list()
        with_reserve_runtime = list()
        for _ in range(repeat_number):
            without_reserve_runtime.append(run_test(without_reserve_exec, size))
            with_reserve_runtime.append(run_test(with_reserve_exec, size))
        print("Without Reserve:\n Max runtime: {}, Min runtime {}, Average runtime {}".format(max(without_reserve_runtime), min(without_reserve_runtime), sum(without_reserve_runtime)/ repeat_number))
        print("With Reserve:\n Max runtime: {}, Min runtime {}, Average runtime {}".format(max(with_reserve_runtime), min(with_reserve_runtime), sum(with_reserve_runtime)/ repeat_number))


if __name__ == "__main__":
    main()

