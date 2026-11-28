# validation check against small known workload
from experiments import simulate, generate_workload, count_switches, ALGORITHMS


def test_known_workload():
    workload = [('P1', 0, 5), ('P2', 1, 3), ('P3', 2, 1)]
    # FCFS: P1 0-5, P2 5-8, P3 8-9
    # SJF: P1 0-5, P3 5-6, P2 6-9
    # RR-2: P1 0-2, P2 2-4, P3 4-5, P1 5-7, P2 7-8, P1 8-9
    expected = {
        'FCFS': ([('P1', 0, 5), ('P2', 5, 8), ('P3', 8, 9)], 10/3, 19/3, 10/3, 2),
        'SJF': ([('P1', 0, 5), ('P3', 5, 6), ('P2', 6, 9)], 8/3, 17/3, 8/3, 2),
        'RR-2': ([('P1', 0, 2), ('P2', 2, 4), ('P3', 4, 5), ('P1', 5, 7),
                  ('P2', 7, 8), ('P1', 8, 9)], 10/3, 19/3, 1, 5),
    }
    for algorithm, values in expected.items():
        metrics, chart, _ = simulate(workload, algorithm)
        actual = [(s['pid'], s['start'], s['end']) for s in chart]
        assert actual == values[0], (algorithm, actual)
        for key, value in zip(['Average Waiting Time', 'Average Turnaround Time',
                               'Average Response Time', 'Context Switches'], values[1:]):
            assert abs(metrics[key] - value) < 1e-9, (algorithm, key, metrics[key], value)
        assert abs(metrics['Throughput'] - 3/9) < 1e-9


def test_idle_and_single_process():
    for algorithm in ALGORITHMS:
        metrics, _, _ = simulate([('P1', 3, 5), ('P2', 10, 2)], algorithm)
        assert metrics['Average Waiting Time'] == 0
        assert metrics['Average Response Time'] == 0
        assert metrics['Context Switches'] == 0
        assert abs(metrics['Throughput'] - 2/12) < 1e-9
    _, chart, _ = simulate([('P1', 0, 9)], 'RR-2')
    assert count_switches(chart) == 0


def test_random_workloads():
    for kind in ['Short-burst', 'CPU-heavy', 'Mixed']:
        workload = generate_workload(kind, 50, 42)
        assert workload == generate_workload(kind, 50, 42)
        for algorithm in ALGORITHMS:
            metrics, chart, processes = simulate(workload, algorithm)
            for process in processes:
                segments = [s for s in chart if s['pid'] == process.pid]
                assert sum(s['end'] - s['start'] for s in segments) == process.burst_time
                assert segments[0]['start'] >= process.arrival_time
                assert segments[-1]['end'] == process.completion_time
                assert process.waiting_time >= 0
                assert process.response_time >= process.arrival_time
            assert all(a['end'] <= b['start'] for a, b in zip(chart, chart[1:]))
            assert all(v >= 0 for v in metrics.values())


if __name__ == '__main__':
    test_known_workload()
    test_idle_and_single_process()
    test_random_workloads()
    print('All validation checks passed.')
