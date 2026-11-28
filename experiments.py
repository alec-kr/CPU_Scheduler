"""CIS 578: batch comparison using the existing CPU scheduler."""
import argparse
import csv
import random
from pathlib import Path
from project import Process, CPUScheduler

WORKLOADS = ['Short-burst', 'CPU-heavy', 'Mixed']
ALGORITHMS = ['FCFS', 'SJF', 'RR-2', 'RR-4', 'RR-8']
METRICS = ['Average Waiting Time', 'Average Turnaround Time',
           'Average Response Time', 'Throughput', 'Context Switches']


def generate_workload(workload, count, seed):
    rng = random.Random(seed)
    bursts = []
    for i in range(count):
        if workload == 'Short-burst' or (workload == 'Mixed' and i < count // 2):
            bursts.append(rng.randint(1, 5))
        else:
            bursts.append(rng.randint(8, 20))
    rng.shuffle(bursts)
    processes = []
    for i in range(count):
        processes.append(('P' + str(i + 1), rng.randint(0, 100), bursts[i]))
    # Arrival order, with the original process order breaking ties.
    return sorted(processes, key=lambda p: p[1])


def count_switches(chart):
    # Count direct changes between distinct processes, including after completion.
    # Do not count idle transitions, first dispatch, or consecutive slices of one PID.
    switches = 0
    for i in range(1, len(chart)):
        previous = chart[i - 1]
        current = chart[i]
        if (previous['pid'] != 'Idle' and current['pid'] != 'Idle'
                and previous['pid'] != current['pid']
                and previous['end'] == current['start']):
            switches += 1
    return switches


def simulate(workload, algorithm):
    scheduler = CPUScheduler()
    # The original scheduler changes Process objects, so create new ones each run.
    for pid, arrival, burst in workload:
        scheduler.add_process(Process(pid, arrival, burst))
    if algorithm == 'FCFS':
        chart = scheduler.fcfs()
    elif algorithm == 'SJF':
        chart = scheduler.sjf_non_preemptive()
    else:
        chart = scheduler.round_robin(int(algorithm.split('-')[1]))

    metrics = scheduler.calculate_metrics()
    # Elapsed simulated time from t=0 to final completion, including idle time.
    metrics['Throughput'] = len(workload) / scheduler.current_time
    metrics['Context Switches'] = count_switches(chart)
    return metrics, chart, scheduler.processes


def run_experiments(count, trials, base_seed, output):
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    with (output / 'workloads.csv').open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Workload', 'Trial', 'Seed', 'PID', 'Arrival', 'Burst'])
        for i, workload_type in enumerate(WORKLOADS):
            for trial in range(1, trials + 1):
                seed = base_seed + i * trials + trial - 1
                workload = generate_workload(workload_type, count, seed)
                for pid, arrival, burst in workload:
                    writer.writerow([workload_type, trial, seed, pid, arrival, burst])
                for algorithm in ALGORITHMS:
                    metrics, _, _ = simulate(workload, algorithm)
                    row = {'Workload': workload_type, 'Trial': trial,
                           'Seed': seed, 'Algorithm': algorithm}
                    row.update(metrics)
                    rows.append(row)

    with (output / 'trial_results.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Workload', 'Trial', 'Seed', 'Algorithm'] + METRICS)
        writer.writeheader()
        writer.writerows(rows)

    summary = []
    for workload_type in WORKLOADS:
        for algorithm in ALGORITHMS:
            selected = [r for r in rows if r['Workload'] == workload_type and r['Algorithm'] == algorithm]
            row = {'Workload': workload_type, 'Algorithm': algorithm}
            for metric in METRICS:
                row[metric] = sum(r[metric] for r in selected) / len(selected)
            summary.append(row)
    with (output / 'summary.csv').open('w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Workload', 'Algorithm'] + METRICS)
        writer.writeheader()
        writer.writerows(summary)
    print('Completed', len(rows), 'simulations. Results saved to', output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CPU scheduling experiments')
    parser.add_argument('--processes', type=int, default=50)
    parser.add_argument('--trials', type=int, default=100)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--output', type=Path, default=Path('results'))
    args = parser.parse_args()
    if args.processes < 1 or args.trials < 1:
        parser.error('Processes and trials must be positive')
    run_experiments(args.processes, args.trials, args.seed, args.output)
