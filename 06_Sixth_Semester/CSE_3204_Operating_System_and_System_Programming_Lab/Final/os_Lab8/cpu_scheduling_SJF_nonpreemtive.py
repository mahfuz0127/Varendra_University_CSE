# SJF Scheduling (Non-Preemptive)

processes = []
n = int(input("Enter number of processes: "))

for i in range(n):
    pid = input(f"Enter Process ID {i+1}: ")
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    processes.append([pid, at, bt])

print("\nProcess List:")
print("PID\tAT\tBT")
for p in processes:
    print(f"{p[0]}\t{p[1]}\t{p[2]}")


def sjf(processes):

    current_time = 0
    completed = 0
    gantt = []
    results = []

    # To keep track of completed processes
    done = [False] * len(processes)

    while completed < len(processes):

        # Find processes that have arrived and are not completed
        available = []

        for i in range(len(processes)):
            if not done[i] and processes[i][1] <= current_time:
                available.append(i)

        # If no process has arrived, move time forward
        if not available:
            current_time = min(
                processes[i][1]
                for i in range(len(processes))
                if not done[i]
            )
            continue

        # Select process with shortest Burst Time
        # If burst time is same, select smaller Arrival Time
        selected = min(
            available,
            key=lambda i: (processes[i][2], processes[i][1])
        )

        pid = processes[selected][0]
        at = processes[selected][1]
        bt = processes[selected][2]

        start_time = current_time
        completion_time = start_time + bt

        turnaround_time = completion_time - at
        waiting_time = turnaround_time - bt

        gantt.append([pid, start_time, completion_time])

        results.append([
            pid,
            at,
            bt,
            completion_time,
            turnaround_time,
            waiting_time
        ])

        current_time = completion_time
        done[selected] = True
        completed += 1

    # Process Table
    print("\nSJF Scheduling:")
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    total_tat = 0
    total_wt = 0

    for p in results:
        print(
            f"{p[0]}\t{p[1]}\t{p[2]}\t"
            f"{p[3]}\t{p[4]}\t{p[5]}"
        )

        total_tat += p[4]
        total_wt += p[5]

    # Average TAT and WT
    avg_tat = total_tat / len(results)
    avg_wt = total_wt / len(results)

    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")

    # Gantt Chart
    print("\nGantt Chart:")

    for p in gantt:
        print(f"|  {p[0]}  ", end="")
    print("|")

    print(gantt[0][1], end="")
    for p in gantt:
        print(f"    {p[2]} ", end="")
    print()


sjf(processes)