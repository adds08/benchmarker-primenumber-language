import sys
import os
import subprocess
import json
import csv
from datetime import datetime
from collections import defaultdict

# Default argument values
numberlimit = 5000
iterations = 1

# Parse CLI args
for arg in sys.argv[1:]:
    if arg.startswith("numberlimit="):
        try:
            numberlimit = int(arg.split("=", 1)[1])
        except:
            pass
    elif arg.startswith("iteration="):
        try:
            iterations = int(arg.split("=", 1)[1])
        except:
            pass

programs = {
    "python": ["python3", "test.py"],
    "go": ["go", "run", "test.go"],
    "php": ["php", "test.php"],
    "dart": ["dart", "test.dart"],
    "node": ["node", "test.js"]
}

# We will collect results grouped by iteration
grouped_results = []

for iter_num in range(1, iterations + 1):
    print(f"\n=== Iteration {iter_num} of {iterations} ===")
    iteration_entry = {
        "iteration": iter_num,
        "numberlimit": numberlimit,
        "data": []
    }
    for lang, base_cmd in programs.items():
        try:
            print(f"Running {lang} benchmark with numberlimit={numberlimit}...")
            cmd = base_cmd + [str(numberlimit)]
            output = subprocess.check_output(cmd, text=True).strip()
            print(f"Raw output from {lang}: '{output}'")

            parts = [p.strip() for p in output.split(",")]
            if len(parts) != 2:
                raise ValueError(f"Unexpected output format from {lang}: '{output}'")

            if "=" not in parts[0] or "=" not in parts[1]:
                raise ValueError(f"Invalid key=value format in output from {lang}: '{output}'")

            computePrime1_ms = float(parts[0].split("=", 1)[1])
            computePrime2_ms = float(parts[1].split("=", 1)[1])

            iteration_entry["data"].append({
                "language": lang,
                "computePrime1_ms": computePrime1_ms,
                "computePrime2_ms": computePrime2_ms
            })

        except Exception as e:
            print(f"Error running {lang} on iteration {iter_num}: {e}")

    grouped_results.append(iteration_entry)

if grouped_results:
    # os.makedirs("benchmark", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_file = f"benchmark-dashboard/benchmark/all_benchmarks_{timestamp}.json"
    csv_file = f"benchmark-dashboard/benchmark/all_benchmarks_{timestamp}.csv"

    # Save JSON in grouped format
    with open(json_file, "w") as f:
        json.dump(grouped_results, f, indent=4)

    # For CSV: flatten data rows with iteration and numberlimit repeated
    with open(csv_file, "w", newline="") as f:
        fieldnames = ["iteration", "numberlimit", "language", "computePrime1_ms", "computePrime2_ms"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for iteration_entry in grouped_results:
            iter_num = iteration_entry["iteration"]
            num_limit = iteration_entry["numberlimit"]
            for data in iteration_entry["data"]:
                row = {
                    "iteration": iter_num,
                    "numberlimit": num_limit,
                    "language": data["language"],
                    "computePrime1_ms": data["computePrime1_ms"],
                    "computePrime2_ms": data["computePrime2_ms"]
                }
                writer.writerow(row)

    print(f"\n✅ Benchmark completed. Results saved to {json_file} and {csv_file}")
else:
    print("\n⚠️ No successful benchmark results to save.")
