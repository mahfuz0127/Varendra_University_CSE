process = []
n = int(input("Enter the number of process: "))

for i in range(n):
    pid = input(f"Enter process id {i+1}: ")
    at = int(input("Arrival time: "))
    bt = int(input("Burst time: "))
    process.append([pid,at,bt])
    
print("\nProcess List:")
print("PID\tAT\tBT")
for p in process:
    print(f"{p[0]}\t{p[1]}\t{p[2]}")
    
def SJF(process):
    current_time = 0
    completed = 0
    gantt = []
    results = []
    
    done = [False] * len(process)
    
    while completed < len(process):
        available = []
        for i in range(len(process)):
            if not done[i] and process[i][1] <= current_time:
                available.append(i)

        if not available:
            current_time = min(
                process[i][1] 
                for i in range(len(process))
                if not done[i]
            )
    