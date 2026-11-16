# Input
processes = [
    {"id": "P1", "at": 0, "bt": 10, "priority": 3},
    {"id": "P2", "at": 1, "bt": 5,  "priority": 1},
    {"id": "P3", "at": 2, "bt": 8,  "priority": 4},
    {"id": "P4", "at": 3, "bt": 6,  "priority": 2},
    {"id": "P5", "at": 4, "bt": 4,  "priority": 5},
]

# Initialization
time = 0
completed = {}
gantt = []
ready = []

# Sort by arrival time
processes.sort(key=lambda x: x["at"])
i = 0
n = len(processes)

# Start simulation
while i < n or ready:

    # Add arriving processes
    while i < n and processes[i]["at"] <= time:
        ready.append(processes[i])
        i += 1

    # If no process is ready, advance time
    if not ready:
        time = processes[i]["at"]
        continue

    # Select highest priority (smaller number = higher priority)
    ready.sort(key=lambda x: (x["priority"], x["at"]))
    current = ready.pop(0)

    start = time
    time += current["bt"]
    ct = time

    gantt.append((current["id"], start, ct))
    completed[current["id"]] = ct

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