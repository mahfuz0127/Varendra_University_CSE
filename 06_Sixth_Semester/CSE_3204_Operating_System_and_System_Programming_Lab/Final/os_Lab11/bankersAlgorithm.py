n = int(input("Enter the number of processes: "))
m = int(input("Enter the number of resources: "))

total_resources = list(map(int, input("Enter total instances of each resource: ").split()))

Allocation = []
print("Enter the allocation matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    Allocation.append(row)
  
Max = []
print("\nEnter the maximum matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    Max.append(row)

print("\nTotal resources in the system:")
print(total_resources)

print("\nAllocation matrix:")
for row in Allocation:
    print(row)
    
print("\nMaximum matrix:")
for row in Max:
    print(row)

Available = []
for j in range(m):
    allocated_sum = sum(Allocation[i][j] for i in range(n))
    Available.append(total_resources[j] - allocated_sum)

need = []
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
                
                safe_sequence.append(f"P{i}")
                finish[i] = True
                found = True
                
                print(f"Process P{i} finished -> Updated Available: {work}")
                break
    
    if not found:
        break

if len(safe_sequence) == n:
    print("\nSystem is in a SAFE state.")
    print("Safe Sequence:", " -> ".join(safe_sequence))
else:
    print("\nSystem is in an UNSAFE state (Deadlock risk).")