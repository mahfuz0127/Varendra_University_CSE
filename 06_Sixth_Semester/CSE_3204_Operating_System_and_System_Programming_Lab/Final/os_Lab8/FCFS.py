def fcfs_with_user_input():
    # 1. Get the total number of processes
    n = int(input("Enter the number of processes: "))
    
    processes = []
    
    # 2. Get Arrival Time and Burst Time for each process
    for i in range(n):
        print(f"\nFor Process P{i+1}:")
        at = int(input("  Arrival Time: "))
        bt = int(input("  Burst Time: "))
        processes.append({'id': i+1, 'at': at, 'bt': bt})
        
    # 3. Sort processes based on Arrival Time
    processes.sort(key=lambda x: x['at'])
    
    completion_time = [0] * n
    turnaround_time = [0] * n
    waiting_time = [0] * n
    
    # 4. Calculate times for the first process
    completion_time[0] = processes[0]['at'] + processes[0]['bt']
    turnaround_time[0] = completion_time[0] - processes[0]['at']
    waiting_time[0] = turnaround_time[0] - processes[0]['bt']
    
    # 5. Calculate times for the rest of the processes
    for i in range(1, n):
        # The process starts only after the previous one finishes OR when it arrives (whichever is later)
        start_time = max(completion_time[i-1], processes[i]['at'])
        
        completion_time[i] = start_time + processes[i]['bt']
        turnaround_time[i] = completion_time[i] - processes[i]['at']
        waiting_time[i] = turnaround_time[i] - processes[i]['bt']
        
    # 6. Print the final table
    print("\nProcess | Arrival | Burst | Waiting | Turnaround | Completion")
    print("-" * 65)
    for i in range(n):
        pid = processes[i]['id']
        at = processes[i]['at']
        bt = processes[i]['bt']
        wt = waiting_time[i]
        tat = turnaround_time[i]
        ct = completion_time[i]
        
        print(f"P{pid}\t| {at}\t  | {bt}\t| {wt}\t  | {tat}\t       | {ct}")

# Run the program
if __name__ == "__main__":
    fcfs_with_user_input()