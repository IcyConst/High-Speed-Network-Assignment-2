import statistics

#data = [316,297,115,299,403,380,210,503,30,254,578,547,60,141,167,331]  # Task 4 ECMP Result = 25866.50
data = [181,175,195,196,139,166,193,165,225,203,237,170,195,187,154,151]  # Task 4 Oblivious Result = 643.94
#data = [135,197,145,207,231,186,185,184,198,161,178,184,160,175,198,251]  # Task 4 REPS Result = 804.81


# 1. 计算平均值 (Mean)
mean_val = statistics.mean(data)

# 2. 计算总体方差 (Population Variance)
# 注：在评估一组固定硬件（如8个交换机）的负载均衡时，通常使用总体方差 (Divide by N)
variance_val = statistics.pvariance(data)

# 如果你需要样本方差 (Sample Variance, Divide by N-1)，可以用这个：
# sample_variance_val = statistics.variance(data)

print(f"数据列表: {data}")
print(f"平均值 (Mean): {mean_val}")
print(f"方差 (Variance): {variance_val:.2f}")

# 打印详细计算过程（方便你写作业过程）
print("\n--- 计算过程详情 ---")
print(f"1. 平均值 = Sum / 16 = {sum(data)} / 16 = {mean_val}")
print(f"2. 每个数与平均值的差的平方:")
for x in data:
    diff_sq = (x - mean_val) ** 2
    print(f"   ({x} - {mean_val})^2 = {diff_sq:.2f}")

print(f"3. 平方差之和 = {sum((x - mean_val) ** 2 for x in data):.2f}")
print(f"4. 方差 = 平方差之和 / 16 = {variance_val:.2f}")