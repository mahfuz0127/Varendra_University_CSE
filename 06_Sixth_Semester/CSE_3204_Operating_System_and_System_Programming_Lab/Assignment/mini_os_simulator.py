"""
Mini Operating System Simulator
Course : Operating System and System Programming (CSE 3203)

Modules implemented
  1. CPU Scheduling      : FCFS, SJF, Round Robin, Priority
  2. Memory Management   : First Fit, Best Fit, Worst Fit, Next Fit
  3. Page Replacement    : FIFO, LRU, Optimal
  5. Deadlock Handling   : Banker's Algorithm
  6. File Management     : Sequential, Indexed, Linked allocation
"""

from collections import deque
import random
import matplotlib.pyplot as plt


# =====================================================================
# Input helpers
# =====================================================================
def read_int(prompt, minimum=None, default=None):
    while True:
        raw = input(prompt).strip()
        if raw == "" and default is not None:
            return default
        try:
            value = int(raw)
            if minimum is not None and value < minimum:
                print(f"  Please enter a number >= {minimum}.")
                continue
            return value
        except ValueError:
            print("  Invalid number, try again.")


def read_int_list(prompt, count):
    while True:
        parts = input(prompt).split()
        try:
            values = [int(x) for x in parts]
            if len(values) == count:
                return values
        except ValueError:
            pass
        print(f"  Please enter exactly {count} integers separated by spaces.")


def use_sample():
    print("  1) Use sample data")
    print("  2) Enter my own data")
    return read_int("  Choice [1]: ", 1, default=1) == 1


def header(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


# =====================================================================
# MODULE 1 : CPU SCHEDULING
# =====================================================================
def merge_timeline(timeline):
    """Join consecutive slices that belong to the same process."""
    merged = []
    for pid, start, end in timeline:
        if merged and merged[-1][0] == pid and merged[-1][2] == start:
            merged[-1] = (pid, merged[-1][1], end)
        else:
            merged.append((pid, start, end))
    return merged


def run_nonpreemptive(procs, key):
    """Generic non-preemptive scheduler (FCFS / SJF / Priority)."""
    remaining = list(procs)
    t = 0
    timeline = []
    while remaining:
        ready = [p for p in remaining if p["at"] <= t]
        if not ready:
            nxt = min(p["at"] for p in remaining)
            timeline.append(("Idle", t, nxt))
            t = nxt
            continue
        p = min(ready, key=key)
        remaining.remove(p)
        timeline.append((p["pid"], t, t + p["bt"]))
        t += p["bt"]
    return merge_timeline(timeline)


def run_fcfs(procs):
    return run_nonpreemptive(procs, key=lambda p: (p["at"], p["pid"]))


def run_sjf(procs):
    return run_nonpreemptive(procs, key=lambda p: (p["bt"], p["at"], p["pid"]))


def run_priority(procs):
    # smaller number = higher priority
    return run_nonpreemptive(procs, key=lambda p: (p["pr"], p["at"], p["pid"]))


def run_round_robin(procs, quantum):
    order = sorted(procs, key=lambda p: (p["at"], p["pid"]))
    remaining = {p["pid"]: p["bt"] for p in procs}
    queue = deque()
    timeline = []
    t = 0
    i = 0
    n = len(order)

    def admit():
        nonlocal i
        while i < n and order[i]["at"] <= t:
            queue.append(order[i]["pid"])
            i += 1

    admit()
    while queue or i < n:
        if not queue:
            nxt = order[i]["at"]
            timeline.append(("Idle", t, nxt))
            t = nxt
            admit()
            continue
        pid = queue.popleft()
        run = min(quantum, remaining[pid])
        timeline.append((pid, t, t + run))
        t += run
        remaining[pid] -= run
        admit()                      # new arrivals go before the preempted one
        if remaining[pid] > 0:
            queue.append(pid)
    return merge_timeline(timeline)


def compute_metrics(procs, timeline):
    completion = {}
    for pid, _, end in timeline:
        if pid != "Idle":
            completion[pid] = end
    rows = []
    for p in procs:
        ct = completion[p["pid"]]
        tat = ct - p["at"]
        wt = tat - p["bt"]
        rows.append((p["pid"], p["at"], p["bt"], p["pr"], ct, tat, wt))
    avg_wt = sum(r[6] for r in rows) / len(rows)
    avg_tat = sum(r[5] for r in rows) / len(rows)
    return rows, avg_wt, avg_tat


def print_gantt(timeline):
    bar = "|"
    times = f"{timeline[0][1]:<4}"
    for pid, start, end in timeline:
        width = max(4, (end - start) * 2)
        bar += pid.center(width) + "|"
        times += str(end).rjust(width + 1)
    print("\nGantt Chart:")
    print(bar)
    print(times)


def report_scheduler(name, procs, timeline):
    header(name)
    rows, avg_wt, avg_tat = compute_metrics(procs, timeline)
    print(f"{'PID':<6}{'AT':>5}{'BT':>5}{'PR':>5}{'CT':>6}{'TAT':>6}{'WT':>6}")
    for r in rows:
        print(f"{r[0]:<6}{r[1]:>5}{r[2]:>5}{r[3]:>5}{r[4]:>6}{r[5]:>6}{r[6]:>6}")
    print_gantt(timeline)
    print(f"\nAverage Waiting Time    : {avg_wt:.2f}")
    print(f"Average Turnaround Time : {avg_tat:.2f}")
    return avg_wt, avg_tat


def plot_gantt(results):
    """results: list of (algorithm name, timeline)."""
    fig, axes = plt.subplots(len(results), 1, figsize=(10, 1.8 * len(results) + 0.6),
                             squeeze=False)
    cmap = plt.get_cmap("tab20")
    colour = {}
    for ax, (name, timeline) in zip(axes[:, 0], results):
        for pid, start, end in timeline:
            if pid == "Idle":
                c = "lightgray"
            else:
                c = colour.setdefault(pid, cmap(len(colour) % 20))
            ax.barh(0, end - start, left=start, color=c, edgecolor="black")
            ax.text((start + end) / 2, 0, pid, ha="center", va="center", fontsize=9)
        ax.set_title(name, fontsize=10)
        ax.set_yticks([])
        ax.set_xticks(sorted({s for _, s, _ in timeline} | {timeline[-1][2]}))
    axes[-1, 0].set_xlabel("Time")
    plt.tight_layout()
    plt.show()


def module_cpu_scheduling():
    header("MODULE 1 : CPU SCHEDULING SIMULATOR")
    if use_sample():
        procs = [
            {"pid": "P1", "at": 0, "bt": 8, "pr": 3},
            {"pid": "P2", "at": 1, "bt": 4, "pr": 1},
            {"pid": "P3", "at": 2, "bt": 9, "pr": 4},
            {"pid": "P4", "at": 3, "bt": 5, "pr": 2},
        ]
    else:
        n = read_int("  Number of processes: ", 1)
        procs = []
        for i in range(n):
            pid = input(f"  Process {i+1} ID [P{i+1}]: ").strip() or f"P{i+1}"
            at = read_int("    Arrival time : ", 0)
            bt = read_int("    Burst time   : ", 1)
            pr = read_int("    Priority (lower = higher) [0]: ", 0, default=0)
            procs.append({"pid": pid, "at": at, "bt": bt, "pr": pr})

    print("\n  1) FCFS   2) SJF   3) Round Robin   4) Priority   5) Compare all")
    choice = read_int("  Choice [5]: ", 1, default=5)
    chosen = [1, 2, 3, 4] if choice == 5 else [choice]

    quantum = 2
    if 3 in chosen:
        quantum = read_int("  Time quantum [2]: ", 1, default=2)

    names = {1: "FCFS", 2: "SJF (non-preemptive)",
             3: f"Round Robin (q={quantum})", 4: "Priority (non-preemptive)"}
    summary, plots = [], []
    for c in chosen:
        if c == 1:
            tl = run_fcfs(procs)
        elif c == 2:
            tl = run_sjf(procs)
        elif c == 3:
            tl = run_round_robin(procs, quantum)
        else:
            tl = run_priority(procs)
        awt, atat = report_scheduler(names[c], procs, tl)
        summary.append((names[c], awt, atat))
        plots.append((names[c], tl))

    if len(summary) > 1:
        header("SCHEDULING COMPARISON")
        print(f"{'Algorithm':<28}{'Avg WT':>10}{'Avg TAT':>10}")
        for n_, w, t in summary:
            print(f"{n_:<28}{w:>10.2f}{t:>10.2f}")
    plot_gantt(plots)


# =====================================================================
# MODULE 2 : MEMORY MANAGEMENT  (based on contiguousmemory.py)
# =====================================================================
class MemoryBlock:
    def __init__(self, size):
        self.size = size
        self.free = True
        self.process = None
        self.used = 0            # size of the process stored here


def display_memory(memory):
    print("\nAllocation Status:")
    for i, block in enumerate(memory):
        if block.free:
            print(f"  Block {i+1}: {block.size:>4} KB -> FREE")
        else:
            print(f"  Block {i+1}: {block.size:>4} KB -> {block.process} "
                  f"({block.used} KB used, {block.size - block.used} KB wasted)")


def first_fit(memory, size, name):
    for i, block in enumerate(memory):
        if block.free and block.size >= size:
            return i
    return None


def best_fit(memory, size, name):
    best, best_frag = None, float("inf")
    for i, block in enumerate(memory):
        if block.free and block.size >= size and block.size - size < best_frag:
            best, best_frag = i, block.size - size
    return best


def worst_fit(memory, size, name):
    worst, worst_frag = None, -1
    for i, block in enumerate(memory):
        if block.free and block.size >= size and block.size - size > worst_frag:
            worst, worst_frag = i, block.size - size
    return worst


def next_fit(memory, size, name, start):
    n = len(memory)
    for step in range(n):
        i = (start + step) % n
        if memory[i].free and memory[i].size >= size:
            return i
    return None


def run_allocation(sizes, processes, strategy):
    memory = [MemoryBlock(s) for s in sizes]
    start = 0                                  # pointer used by Next Fit
    failed = []
    for i, p in enumerate(processes):
        name = f"P{i+1}"
        if strategy == "Next Fit":
            idx = next_fit(memory, p, name, start)
            if idx is not None:
                start = (idx + 1) % len(memory)
        elif strategy == "First Fit":
            idx = first_fit(memory, p, name)
        elif strategy == "Best Fit":
            idx = best_fit(memory, p, name)
        else:
            idx = worst_fit(memory, p, name)

        if idx is None:
            failed.append((name, p))
            print(f"  {name} ({p} KB) cannot be allocated")
        else:
            blk = memory[idx]
            blk.free, blk.process, blk.used = False, name, p
            print(f"  {name} ({p} KB) -> Block {idx+1} ({blk.size} KB)")
    return memory, failed


def fragmentation_report(memory):
    internal = sum(b.size - b.used for b in memory if not b.free)
    external = sum(b.size for b in memory if b.free)
    largest = max((b.size for b in memory if b.free), default=0)
    return internal, external, largest


def plot_memory(results):
    fig, axes = plt.subplots(len(results), 1, figsize=(11, 1.6 * len(results) + 0.8),
                             squeeze=False)
    for ax, (name, memory) in zip(axes[:, 0], results):
        left = 0
        for i, b in enumerate(memory):
            if b.free:
                ax.barh(0, b.size, left=left, color="lightgray", edgecolor="black")
                label = f"B{i+1}\nfree"
            else:
                ax.barh(0, b.used, left=left, color="lightblue", edgecolor="black")
                ax.barh(0, b.size - b.used, left=left + b.used, color="salmon",
                        edgecolor="black", hatch="//")
                label = f"B{i+1}:{b.process}"
            ax.text(left + b.size / 2, 0, label, ha="center", va="center", fontsize=8)
            left += b.size
        ax.set_title(name, fontsize=10)
        ax.set_yticks([])
    axes[-1, 0].set_xlabel("Memory (KB)   [blue = used, red hatch = internal fragmentation, grey = free]")
    plt.tight_layout()
    plt.show()


def module_memory():
    header("MODULE 2 : MEMORY MANAGEMENT (Contiguous Allocation)")
    if use_sample():
        sizes = [100, 500, 200, 300, 600]
        processes = [212, 417, 112, 426]
    else:
        n = read_int("  Number of memory blocks: ", 1)
        sizes = read_int_list("  Block sizes (KB, space separated): ", n)
        m = read_int("  Number of processes: ", 1)
        processes = read_int_list("  Process sizes (KB, space separated): ", m)

    print(f"\n  Memory blocks : {sizes}")
    print(f"  Processes     : {processes}")

    algos = ["First Fit", "Best Fit", "Worst Fit", "Next Fit"]
    results, stats = [], []
    for algo in algos:
        print(f"\n---------- {algo.upper()} ----------")
        memory, failed = run_allocation(sizes, processes, algo)
        display_memory(memory)
        internal, external, largest = fragmentation_report(memory)
        print(f"  Internal fragmentation : {internal} KB")
        print(f"  Free memory (external) : {external} KB (largest free block {largest} KB)")
        results.append((algo, memory))
        stats.append((algo, internal, external, len(failed)))

    header("FRAGMENTATION ANALYSIS")
    print(f"{'Algorithm':<12}{'Internal':>10}{'External':>10}{'Failed':>8}")
    for a, i, e, f in stats:
        print(f"{a:<12}{i:>8} KB{e:>8} KB{f:>8}")

    plot_memory(results)

    x = range(len(algos))
    plt.figure(figsize=(8, 5))
    plt.bar([i - 0.2 for i in x], [s[1] for s in stats], 0.4, label="Internal fragmentation")
    plt.bar([i + 0.2 for i in x], [s[2] for s in stats], 0.4, label="Free memory (external)")
    plt.xticks(list(x), algos)
    plt.ylabel("KB")
    plt.title("Fragmentation Comparison")
    plt.legend()
    plt.show()


# =====================================================================
# MODULE 3 : PAGE REPLACEMENT
# =====================================================================
def page_replacement(pages, frame_count, algo):
    frames = [None] * frame_count
    fifo_queue = deque()
    last_used = {}
    faults = 0
    steps = []                                # (page, snapshot, hit)

    for idx, page in enumerate(pages):
        hit = page in frames
        if not hit:
            faults += 1
            if None in frames:
                slot = frames.index(None)
            else:
                if algo == "FIFO":
                    victim = fifo_queue.popleft()
                elif algo == "LRU":
                    victim = min(frames, key=lambda f: last_used[f])
                else:  # Optimal
                    def next_use(f):
                        future = pages[idx + 1:]
                        return future.index(f) if f in future else float("inf")
                    victim = max(frames, key=next_use)
                slot = frames.index(victim)
            frames[slot] = page
            fifo_queue.append(page)
        last_used[page] = idx
        steps.append((page, frames[:], hit))

    hits = len(pages) - faults
    return faults, hits, hits / len(pages), steps


def print_frame_table(algo, pages, frame_count, steps):
    print(f"\n{algo} frame table:")
    print("Page   | " + " ".join(f"{p:>3}" for p in pages))
    print("-------+-" + "-" * (4 * len(pages)))
    for f in range(frame_count):
        cells = [("-" if s[1][f] is None else str(s[1][f])) for s in steps]
        print(f"Frame{f+1} | " + " ".join(f"{c:>3}" for c in cells))
    print("-------+-" + "-" * (4 * len(pages)))
    print("Result | " + " ".join(f"{('H' if s[2] else 'F'):>3}" for s in steps))


def plot_frame_tables(pages, frame_count, all_results):
    fig, axes = plt.subplots(len(all_results), 1,
                             figsize=(max(8, 0.55 * len(pages) + 2), 2.4 * len(all_results)),
                             squeeze=False)
    for ax, (algo, faults, hits, ratio, steps) in zip(axes[:, 0], all_results):
        ax.axis("off")
        cells = [[("" if s[1][f] is None else str(s[1][f])) for s in steps]
                 for f in range(frame_count)]
        cells.append(["H" if s[2] else "F" for s in steps])
        colours = [["white"] * len(steps) for _ in range(frame_count)]
        colours.append(["lightgreen" if s[2] else "salmon" for s in steps])
        rows = [f"Frame {i+1}" for i in range(frame_count)] + ["Hit/Fault"]
        table = ax.table(cellText=cells, rowLabels=rows,
                         colLabels=[str(p) for p in pages],
                         cellColours=colours, loc="center", cellLoc="center")
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        ax.set_title(f"{algo}: {faults} faults, hit ratio {ratio:.2f}", fontsize=10)
    plt.tight_layout()
    plt.show()


def module_page_replacement():
    header("MODULE 3 : PAGE REPLACEMENT")
    if use_sample():
        pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
        frames = 3
    else:
        pages = [int(x) for x in input("  Reference string (space separated): ").split()]
        frames = read_int("  Number of frames: ", 1)

    print(f"\n  Reference string : {pages}")
    print(f"  Frames           : {frames}")

    all_results = []
    for algo in ["FIFO", "LRU", "Optimal"]:
        faults, hits, ratio, steps = page_replacement(pages, frames, algo)
        print_frame_table(algo, pages, frames, steps)
        print(f"  Page faults: {faults}   Hits: {hits}   Hit ratio: {ratio:.2f}")
        all_results.append((algo, faults, hits, ratio, steps))

    header("PAGE REPLACEMENT COMPARISON")
    print(f"{'Algorithm':<10}{'Faults':>8}{'Hits':>6}{'Hit ratio':>11}")
    for a, f, h, r, _ in all_results:
        print(f"{a:<10}{f:>8}{h:>6}{r:>11.2f}")

    plot_frame_tables(pages, frames, all_results)


# =====================================================================
# MODULE 5 : DEADLOCK HANDLING (Banker's Algorithm)
# =====================================================================
def safety_check(available, allocation, maximum):
    n, m = len(allocation), len(available)
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]
    work = available[:]
    finish = [False] * n
    sequence = []
    progress = True
    while progress:
        progress = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allocation[i][j]
                finish[i] = True
                sequence.append(i)
                progress = True
    return all(finish), sequence, need, finish


def print_resource_table(available, allocation, maximum, need):
    n, m = len(allocation), len(available)
    res = [chr(65 + j) for j in range(m)]
    print("\nResource Allocation Table:")
    print(f"{'Proc':<6}{'Allocation':<14}{'Max':<14}{'Need':<14}")
    print(f"{'':<6}{' '.join(res):<14}{' '.join(res):<14}{' '.join(res):<14}")
    for i in range(n):
        a = " ".join(map(str, allocation[i]))
        mx = " ".join(map(str, maximum[i]))
        nd = " ".join(map(str, need[i]))
        print(f"P{i:<5}{a:<14}{mx:<14}{nd:<14}")
    print(f"\nAvailable: {' '.join(f'{r}={v}' for r, v in zip(res, available))}")


def banker_report(available, allocation, maximum):
    safe, seq, need, finish = safety_check(available, allocation, maximum)
    print_resource_table(available, allocation, maximum, need)
    if safe:
        print("\nSystem is in a SAFE state.")
        print("Safe sequence : " + " -> ".join(f"P{i}" for i in seq))
        print("Deadlock detected: NO")
    else:
        stuck = [f"P{i}" for i, f in enumerate(finish) if not f]
        print("\nSystem is in an UNSAFE state.")
        print("Safe sequence : none")
        print("Deadlock detected: YES (possible deadlock among " + ", ".join(stuck) + ")")
    return safe


def module_deadlock():
    header("MODULE 5 : DEADLOCK HANDLING (Banker's Algorithm)")
    print("  1) Sample: safe state")
    print("  2) Sample: deadlock / unsafe state")
    print("  3) Enter my own data")
    choice = read_int("  Choice [1]: ", 1, default=1)

    alloc = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
    maxm = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
    if choice == 1:
        avail = [3, 3, 2]
    elif choice == 2:
        avail = [0, 0, 0]
    else:
        n = read_int("  Number of processes: ", 1)
        m = read_int("  Number of resource types: ", 1)
        alloc = [read_int_list(f"  Allocation of P{i}: ", m) for i in range(n)]
        maxm = [read_int_list(f"  Maximum demand of P{i}: ", m) for i in range(n)]
        avail = read_int_list("  Available resources: ", m)

    safe = banker_report(avail, alloc, maxm)

    # resource request simulation
    if input("\n  Simulate a resource request? (y/n) [n]: ").strip().lower() == "y":
        m = len(avail)
        pid = read_int(f"  Requesting process (0-{len(alloc)-1}): ", 0)
        if pid >= len(alloc):
            print("  No such process.")
            return
        req = read_int_list("  Request vector: ", m)
        need = [maxm[pid][j] - alloc[pid][j] for j in range(m)]
        if any(req[j] > need[j] for j in range(m)):
            print("  DENIED: request exceeds the process's maximum claim.")
        elif any(req[j] > avail[j] for j in range(m)):
            print("  WAIT: resources not currently available.")
        else:
            new_avail = [avail[j] - req[j] for j in range(m)]
            new_alloc = [row[:] for row in alloc]
            for j in range(m):
                new_alloc[pid][j] += req[j]
            ok, seq, _, _ = safety_check(new_avail, new_alloc, maxm)
            if ok:
                print("  GRANTED: system stays safe. Safe sequence: "
                      + " -> ".join(f"P{i}" for i in seq))
            else:
                print("  DENIED: granting the request would leave the system unsafe.")


# =====================================================================
# MODULE 6 : FILE MANAGEMENT
# =====================================================================
def make_disk(size, occupied_ratio=0.2, seed=7):
    rnd = random.Random(seed)
    disk = [None] * size
    for b in rnd.sample(range(size), int(size * occupied_ratio)):
        disk[b] = "#"                        # block already used by something else
    return disk


def free_blocks(disk):
    return [i for i, b in enumerate(disk) if b is None]


def sequential_alloc(disk, files):
    table = []
    for name, size in files:
        start = None
        run = 0
        for i, b in enumerate(disk):
            run = run + 1 if b is None else 0
            if run == size:
                start = i - size + 1
                break
        if start is None:
            table.append((name, size, "FAILED (no contiguous run)"))
            continue
        for i in range(start, start + size):
            disk[i] = name
        table.append((name, size, f"start={start}, length={size}"))
    return table


def indexed_alloc(disk, files):
    table = []
    for name, size in files:
        free = free_blocks(disk)
        if len(free) < size + 1:
            table.append((name, size, "FAILED (not enough free blocks)"))
            continue
        index_block, data = free[0], free[1:size + 1]
        disk[index_block] = name + "*"
        for b in data:
            disk[b] = name
        table.append((name, size, f"index block={index_block}, blocks={data}"))
    return table


def linked_alloc(disk, files):
    table = []
    for name, size in files:
        free = free_blocks(disk)
        if len(free) < size:
            table.append((name, size, "FAILED (not enough free blocks)"))
            continue
        chain = free[:size]
        for b in chain:
            disk[b] = name
        table.append((name, size, "chain: " + " -> ".join(map(str, chain)) + " -> NULL"))
    return table


def print_disk(disk, cols=16):
    print("\nDisk blocks  (# = used by others, . = free, letter = file, * = index block):")
    for r in range(0, len(disk), cols):
        row = disk[r:r + cols]
        cells = []
        for b in row:
            cells.append("." if b is None else b)
        print(f"{r:>4}: " + " ".join(f"{c:<3}" for c in cells))


def plot_disks(results, cols=16):
    fig, axes = plt.subplots(1, len(results), figsize=(6.2 * len(results), 3.6),
                             squeeze=False)
    cmap = plt.get_cmap("tab10")
    for ax, (title, disk) in zip(axes[0], results):
        names = sorted({b.rstrip("*") for b in disk if b not in (None, "#")})
        colour = {n: cmap(i % 10) for i, n in enumerate(names)}
        rows = (len(disk) + cols - 1) // cols
        for i, b in enumerate(disk):
            r, c = divmod(i, cols)
            if b is None:
                fc = "white"
            elif b == "#":
                fc = "lightgray"
            else:
                fc = colour[b.rstrip("*")]
            ax.add_patch(plt.Rectangle((c, rows - 1 - r), 1, 1, facecolor=fc,
                                       edgecolor="black"))
            ax.text(c + 0.5, rows - 1 - r + 0.5, str(i), ha="center",
                    va="center", fontsize=7)
        ax.set_xlim(0, cols)
        ax.set_ylim(0, rows)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title)
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor="lightgray", edgecolor="black"),
               plt.Rectangle((0, 0), 1, 1, facecolor="white", edgecolor="black")]
    fig.legend(handles, ["used by others", "free"], loc="lower center", ncol=2)
    plt.tight_layout()
    plt.show()


def module_file_management():
    header("MODULE 6 : FILE MANAGEMENT (Allocation Methods)")
    if use_sample():
        disk_size = 32
        files = [("A", 5), ("B", 3), ("C", 7), ("D", 4)]
    else:
        disk_size = read_int("  Disk size (blocks) [32]: ", 8, default=32)
        n = read_int("  Number of files: ", 1)
        files = []
        for i in range(n):
            name = input(f"  File {i+1} name (one letter) [{chr(65+i)}]: ").strip()[:1] or chr(65 + i)
            files.append((name.upper(), read_int("    Size (blocks): ", 1)))

    base = make_disk(disk_size)
    print(f"\n  Disk of {disk_size} blocks, files: {files}")
    print_disk(base)

    methods = [("Sequential Allocation", sequential_alloc),
               ("Indexed Allocation", indexed_alloc),
               ("Linked Allocation", linked_alloc)]
    print("\n  1) Sequential   2) Indexed   3) Linked   4) All three")
    choice = read_int("  Choice [4]: ", 1, default=4)
    chosen = methods if choice == 4 else [methods[choice - 1]]

    results = []
    for title, fn in chosen:
        disk = base[:]
        table = fn(disk, files)
        header(title.upper())
        print(f"{'File':<6}{'Size':>5}   Allocation")
        for name, size, info in table:
            print(f"{name:<6}{size:>5}   {info}")
        print_disk(disk)
        results.append((title, disk))
    plot_disks(results)


# =====================================================================
# MAIN MENU
# =====================================================================
def main():
    modules = {
        1: ("CPU Scheduling", module_cpu_scheduling),
        2: ("Memory Management", module_memory),
        3: ("Page Replacement", module_page_replacement),
        4: ("Deadlock Handling (Banker's Algorithm)", module_deadlock),
        5: ("File Management", module_file_management),
    }
    while True:
        header("MINI OPERATING SYSTEM SIMULATOR")
        for k, (name, _) in modules.items():
            print(f"  {k}. {name}")
        print("  0. Exit")
        choice = read_int("\n  Select a module: ", 0)
        if choice == 0:
            print("Goodbye!")
            break
        if choice in modules:
            modules[choice][1]()
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
