# EXP 9 — Memory Hierarchy

def calculate_memory_hierarchy(n, cost, size, hit_rate, access_time):
    total_cost = sum([cost[i] * size[i] for i in range(n)])
    total_size = sum(size)
    c_avg = total_cost / total_size

    if n == 2:
        t_avg = (hit_rate[0] * access_time[0]) + ((1 - hit_rate[0]) * hit_rate[1] * access_time[1])
    elif n == 3:
        t_avg = (hit_rate[0] * access_time[0]) + ((1 - hit_rate[0]) * hit_rate[1] * access_time[1]) + ((1 - hit_rate[0]) * (1 - hit_rate[1]) * hit_rate[2] * access_time[2])
    else:
        raise ValueError("Only 2 or 3 level hierarchy is supported.")

    print(f"\n--- Memory Hierarchy Analysis (n = {n}) ---")
    for i in range(n):
        print(f"Level {i+1}:")
        print(f"  Cost/bit (C{i+1})     = {cost[i]}")
        print(f"  Size (S{i+1})         = {size[i]} bits")
        print(f"  Hit Ratio (H{i+1})    = {hit_rate[i]}")
        print(f"  Access Time (ta{i+1}) = {access_time[i]} μs")
    print("--------------------------------------------")
    print(f"Average Cost/bit       = {c_avg:.7f} INR")
    print(f"Average Access Time    = {t_avg:.1f} μs")
    print("--------------------------------------------")

cost_2 = [0.1, 0.01]
size_2 = [100, 10000]
hit_rate_2 = [0.7, 1.0]
access_time_2 = [1, 50]

cost_3 = [0.1, 0.01, 0.0001]
size_3 = [100, 10000, 1000000]
hit_rate_3 = [0.7, 0.85, 1.0]
access_time_3 = [1, 50, 5000]

calculate_memory_hierarchy(2, cost_2, size_2, hit_rate_2, access_time_2)
calculate_memory_hierarchy(3, cost_3, size_3, hit_rate_3, access_time_3)
