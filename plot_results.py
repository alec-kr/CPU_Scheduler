"""Create comparison graphs from the experiment summary."""
import argparse
import csv
from pathlib import Path
import matplotlib.pyplot as plt
from experiments import WORKLOADS, ALGORITHMS, METRICS


def plot_results(folder):
    with (folder / 'summary.csv').open() as file:
        rows = list(csv.DictReader(file))
    for metric in METRICS:
        fig, ax = plt.subplots(figsize=(9, 5))
        x = list(range(len(WORKLOADS)))
        width = 0.16
        for i, algorithm in enumerate(ALGORITHMS):
            values = []
            for workload in WORKLOADS:
                row = next(r for r in rows if r['Workload'] == workload and r['Algorithm'] == algorithm)
                values.append(float(row[metric]))
            ax.bar([v + (i - 2) * width for v in x], values, width, label=algorithm)
        ax.set_xticks(x, WORKLOADS)
        ax.set_title(metric + ' by workload')
        ax.set_ylabel('Processes / time unit' if metric == 'Throughput' else
                      'Switches per trial' if metric == 'Context Switches' else 'Time units')
        ax.legend()
        ax.grid(axis='y', alpha=0.25)
        fig.tight_layout()
        fig.savefig(folder / (metric.lower().replace(' ', '_') + '.png'), dpi=160)
        plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('results'))
    args = parser.parse_args()
    plot_results(args.output)
