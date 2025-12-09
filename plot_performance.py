import matplotlib.pyplot as plt
import csv

def plot_from_csv(filename="performance_data.csv"):
    runs, serial, multitask = [], [], []

    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            runs.append(int(row["Run"]))
            serial.append(float(row["Serial Time (s)"]))
            multitask.append(float(row["Multitask Time (s)"]))

    plt.figure(figsize=(10, 5))
    plt.plot(runs, serial, marker='o', label='Serial', linewidth=2)
    plt.plot(runs, multitask, marker='s', label='Multitask', linewidth=2)

    plt.xlabel("Run Number")
    plt.ylabel("Total Processing Time (s)")
    plt.title("Serial vs Multitasking: Total Processing Time Across 10 Runs")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("reddit_processing_comparison.png")
    plt.show()

if __name__ == "__main__":
    plot_from_csv()
