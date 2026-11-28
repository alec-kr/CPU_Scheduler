# CIS 578 – Comparison of CPU Scheduling Algorithms

Baseline: [Asmit03/CPU_Scheduler](https://github.com/Asmit03/CPU_Scheduler).
The original scheduler and GUI (`project.py`) are unchanged. The baseline README
states MIT licensing, but neither the supplied copy nor the upstream file listing
contains a standalone LICENSE file. Retain the original attribution and confirm
licensing with the author before redistributing publicly.

## Running the project

Install the baseline dependencies: `python -m pip install matplotlib numpy pandas`.
Tkinter is supplied with many Python distributions (on Debian/Ubuntu install
`python3-tk` if needed). The original GUI runs with `python project.py`.

From the repository directory:

```sh
python test_experiments.py
python experiments.py
python plot_results.py
```

For a smaller test, use `python experiments.py --processes 10 --trials 5 --seed 42 --output small_results`.
Use `python plot_results.py --output small_results` to plot that dataset.

## Experiment design

- 50 processes per trial; 100 trials for each workload type.
- Short-burst: uniform integer CPU bursts from 1 to 5.
- CPU-heavy: uniform integer CPU bursts from 8 to 20.
- Mixed: half short and half long bursts (the extra process is long for odd counts).
- All arrivals: uniform integers from 0 to 100, inclusive.
- Seed 42 through 341 by default, one seed per workload/trial.
- Same workload passed to FCFS, non-preemptive SJF and RR (q=2,4,8).
- Fresh process objects for each algorithm; ties in input ordered by arrival then original generation order.
- 3 x 100 x 5 = 1,500 simulations. Metrics averaged across trials.

## Metrics

Waiting = completion - arrival - burst; turnaround = completion - arrival;
response = first execution - arrival. Throughput = number completed / elapsed
simulated time starting at time zero. Context switches = direct transitions
between distinct processes, including transitions after completion, excluding
idle transitions, initial dispatch, and adjacent slices of the same process.

Context switching is counted, but no switch-time penalty is simulated. Thus
all work-conserving algorithms have identical throughput on a given workload;
the counts indicate potential overhead, not measured CPU execution cost.
SJF assumes burst times are known. The model uses a single CPU, one CPU burst
per process, no I/O and no actual OS-level scheduling.

## Output

- `results/workloads.csv`: all generated input workloads and seeds.
- `results/trial_results.csv`: all individual simulation measurements.
- `results/summary.csv`: mean measurements by workload and algorithm.
- `results/*.png`: five comparison graphs.

`test_experiments.py` checks hand-calculated schedules and metrics, idle gaps,
single-process RR, repeatable workload generation, and basic timeline invariants.
