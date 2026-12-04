# Comparison of CPU Scheduling Algorithms

CIS 578 - Advanced Operating Systems  
University of Michigan-Dearborn  
Alec Ramdhan and Nehasai Kothapally

## Overview

This project compares the performance of First-Come, First-Served (FCFS), non-preemptive Shortest Job First (SJF), and Round Robin (RR) under different workload conditions. It uses the existing [CPU_Scheduler](https://github.com/Asmit03/CPU_Scheduler) repository as the baseline implementation.

The original scheduler and graphical user interface were retained. Additional Python scripts were developed to automatically generate workloads, run repeated simulations, calculate additional performance metrics, and export the results for comparison.

## Requirements

- Python 3
- Tkinter
- Matplotlib
- NumPy
- Pandas

Install the Python dependencies:

```bash
python -m pip install matplotlib numpy pandas
```

Tkinter is included with many Python installations. On Ubuntu or Debian, install it separately if required:

```bash
sudo apt install python3-tk
```

## Running the Project

Run the following commands from the repository directory.

### Run the experiments

```bash
python experiments.py
```

### Generate the graphs

```bash
python plot_results.py
```

The results and graphs are saved in the `results/` directory. Running the experiments again replaces the CSV files in the selected output directory.

### Run the original GUI

```bash
python project.py
```

The original GUI supports FCFS, preemptive and non-preemptive SJF, preemptive and non-preemptive Priority Scheduling, and Round Robin. Only FCFS, non-preemptive SJF, and Round Robin are used in the automated experiments.

## Experimental Setup

| Parameter | Default value |
| --- | --- |
| Processes per trial | 50 |
| Trials per workload | 100 |
| Arrival times | 0-100 time units |
| Short-burst workload | Burst times between 1 and 5 |
| CPU-heavy workload | Burst times between 8 and 20 |
| Mixed workload | Half short and half long bursts |
| Round Robin quantum | 2, 4, and 8 |
| Starting random seed | 42 |
| Total simulations | 1,500 |

Each workload is generated once per trial and passed to all five scheduling configurations. Fixed random seeds are used so that the experiments can be reproduced. New process objects are created for each simulation to prevent one algorithm from affecting the input of another.

The number of processes, trials, starting seed, and output directory can also be changed. For example:

```bash
python experiments.py --processes 10 --trials 5 --seed 42 --output small_results
python plot_results.py --output small_results
```

## Performance Metrics

- **Waiting time:** Time spent waiting for the CPU.
- **Turnaround time:** Time between process arrival and completion.
- **Response time:** Time between process arrival and first execution.
- **Throughput:** Number of completed processes divided by total simulated time from time zero.
- **Context switches:** Number of direct transitions between different processes, including transitions after completion. Initial dispatch, idle transitions, and consecutive slices of the same process are excluded.

## Repository Files

| File | Description |
| --- | --- |
| `project.py` | Original CPU scheduler and GUI |
| `experiments.py` | Workload generation, repeated simulations, metrics and CSV export |
| `plot_results.py` | Generates comparison graphs |
| `EXPERIMENTS.md` | Additional details on the experimental methodology |
| `results/workloads.csv` | Generated processes and random seeds |
| `results/trial_results.csv` | Results of each individual simulation |
| `results/summary.csv` | Average results for each workload and scheduling configuration |
| `results/*.png` | Performance comparison graphs |

## Results

SJF produced the lowest average waiting and turnaround times for all three workloads. Round Robin with a quantum of 2 produced the lowest average response times, but also resulted in more context switches. FCFS and Round Robin with a quantum of 8 produced identical results for the short-burst workload because all processes could complete within one quantum.

The graphs and CSV files included in the repository provide the full results of the 1,500 simulations.

## Limitations

The simulator assumes a single CPU, known CPU burst times and no I/O operations. Context switches are counted, but no additional execution time is assigned to them. Therefore, throughput is the same for the tested algorithms on a given workload. The results represent simulated scheduling behaviour rather than actual operating system performance.

## Acknowledgements

The original scheduling algorithms and GUI were developed by [Asmit03](https://github.com/Asmit03) and are available in the [original repository](https://github.com/Asmit03/CPU_Scheduler).

The original README identifies the project as MIT licensed, but the supplied repository does not contain a standalone LICENSE file. The license terms should be confirmed with the original author before public redistribution.
