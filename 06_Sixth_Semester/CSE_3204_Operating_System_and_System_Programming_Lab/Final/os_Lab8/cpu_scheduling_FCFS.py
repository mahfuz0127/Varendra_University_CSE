# FCFS Scheduling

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


def fcfs(processes):

    # Sort processes according to Arrival Time
    processes.sort(key=lambda x: x[1])

    gantt = []
    current_time = 0

    # Store results
    results = []

    for p in processes:
        pid = p[0]
        at = p[1]
        bt = p[2]

        # CPU remains idle if process has not arrived
        if current_time < at:
            current_time = at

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

    # Process Table
    print("\nFCFS Scheduling:")
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    total_tat = 0
    total_wt = 0

    for p in results:
        print(f"{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}\t{p[4]}\t{p[5]}")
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
        print(f"| {p[0]} ", end="")
    print("|")

    print(gantt[0][1], end="")
    for p in gantt:
        print(f"    {p[2]}", end="")
    print()


fcfs(processes)
