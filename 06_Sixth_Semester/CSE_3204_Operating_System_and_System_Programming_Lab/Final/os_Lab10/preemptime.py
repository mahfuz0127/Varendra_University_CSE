# Input
processes = [
    {"id": "P1", "at": 0, "bt": 10, "priority": 3},
    {"id": "P2", "at": 1, "bt": 5,  "priority": 1},
    {"id": "P3", "at": 2, "bt": 8,  "priority": 2},
]

# Initialization
processes.sort(key=lambda x: x["at"])
n = len(processes)

time = 0
completed = {}
remaining_bt = {p["id"]: p["bt"] for p in processes}
gantt = []
current = None
start = 0

# Start simulation
while len(completed) < n:

    # Find arrived and unfinished processes
    ready = [
        p for p in processes
        if p["at"] <= time and remaining_bt[p["id"]] > 0
    ]

    if not ready:
        time += 1
        continue

    # Select highest priority (smaller number = higher priority)
    ready.sort(key=lambda p: (p["priority"], p["at"]))
    selected = ready[0]["id"]

    # Record process switch
    if selected != current:
        if current is not None:
            gantt.append((current, start, time))

        current = selected
        start = time

    # Execute for one time unit
    remaining_bt[current] -= 1
    time += 1

    # Check completion
    if remaining_bt[current] == 0:
        completed[current] = time
        gantt.append((current, start, time))
        current = None

# Print Gantt Chart
print("\nGantt Chart:")
for p in gantt:
    print(f"| {p[0]} ", end="")
print("|")

print(gantt[0][1], end="")
for p in gantt:
    print(f"    {p[2]}", end="")

# Calculate metrics
total_tat = 0
total_wt = 0

print("\n\nProcess Details:")
print("P\tAT\tBT\tPR\tCT\tTAT\tWT")

for p in processes:
    pid = p["id"]
    at = p["at"]
    bt = p["bt"]
    pr = p["priority"]
    ct = completed[pid]

    tat = ct - at
    wt = tat - bt

    total_tat += tat
    total_wt += wt

    print(f"{pid}\t{at}\t{bt}\t{pr}\t{ct}\t{tat}\t{wt}")

print(f"\nAverage TAT = {total_tat / n:.2f}")
print(f"Average WT  = {total_wt / n:.2f}")