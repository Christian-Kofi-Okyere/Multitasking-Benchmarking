import csv
from serial_code import main as run_serial
from multitasking_code import main as run_multitask

def record_runs(filename="performance_data.csv", runs=10):
    with open(filename, "w", newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Run", "Serial Time (s)", "Multitask Time (s)"])

        for i in range(1, runs + 1):
            print(f"Running test {i}...")
            _, serial_time = run_serial()
            _, multitask_time = run_multitask()
            writer.writerow([i, round(serial_time, 3), round(multitask_time, 3)])

if __name__ == "__main__":
    record_runs()
