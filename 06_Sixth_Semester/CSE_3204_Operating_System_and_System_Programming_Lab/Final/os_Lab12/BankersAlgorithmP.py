n = int(input("Enter the number of processes: "))
m = int(input("Enter the number of resources: "))

total_resources = list(map(int, input("Enter the number of instances of each resource: ").split()))

Allocation = []
Max = []
Available = []
need = []

print("Enter the allocation matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    Allocation.append(row)

print("Enter the maximum matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    Max.append(row)
    
print("\nTotal resources in the system: ", total_resources)

print("\nAllocation matrix:")
for row in Allocation:
    print(row)
    
print("\nMaximum matrix:")
for row in Max:
    print(row)
    
for j in range(m):
    allocated_sum = sum(Allocation[i][j] for i in range(n))
    Available.append(total_resources[j] - allocated_sum)

print("\nAvailable matrix:")
print(Available)    

for i in range(n):  
    row = []
    for j in range(m):
        row.append(Max[i][j] - Allocation[i][j])
    need.append(row)
    
print("\nNeed matrix:")
for row in need:
    print(row)
    
print("\nExecuting Banker's Algorithm to check for safe state...")
print("_" * 50)
print("\nInitial Available resources:", Available)

work = list(Available)
finish = [False] * n
safe_sequence = []

while len(safe_sequence) < n:
    found = False
    for i in range(n):
        if not finish[i]:
            if all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += Allocation[i][j]
                finish[i] = True
                safe_sequence.append(i)
                found = True
                print(f"Process {i} can be executed. Updated Available resources: {work}")
                break
    if not found:
        break
    
if len(safe_sequence) == n:
    print("\nThe system is in a safe state.")
    print("Safe sequence:", ' -> '.join(f"P{p}" for p in safe_sequence))
else:
    print("\nThe system is in an unsafe state. No safe sequence exists.")