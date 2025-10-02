import concurrent.futures
from time import perf_counter


def cpu_intensive_task(task_id: int, n: int):
    """Compute the sum of squares up to n - a CPU-bound task"""
    result = sum(i * i for i in range(n))
    print(f"Task {task_id}: Sum of squares up to {n:,} = {result:,}")
    return result


def main():
    # Create 5 CPU-intensive tasks
    tasks_to_run = [(i, 10000000) for i in range(5)]

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        tasks = [
            executor.submit(cpu_intensive_task, task_id, n)
            for task_id, n in tasks_to_run
        ]
        concurrent.futures.wait(tasks)


if __name__ == "__main__":
    start_time = perf_counter()
    main()
    end_time = perf_counter()
    execution_time = end_time - start_time
    print(f"\nExecution time: {execution_time:.2f} seconds")
