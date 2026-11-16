from collections import deque

processes = [
    {"id": "p1", "at": 0, "bt": 10},
    {"id": "p1", "at": 1, "bt": 5},
    {"id": "p1", "at": 2, "bt": 8},
]

TQ = 3

time = 0
queue = deque()
remaining_bt = {p["id"]: p["bt"] for p in processes}
arrival_map = {p["id"]: p["at"] for p in processes}
completed = {}
gantt = []

processes.sort(key=lambda x: x["at"])

i = 0
while i < len(processes) or queue:
    while i < len(processes) and processes[i]["at"] <= time:
        queue.append(processes[i]["id"])
        i += 1
    
    if not queue:
        time += 1
        continue
    
    current = queue.popleft()
    
    start = time
    exec_time = min(TQ, remaining_bt[current])