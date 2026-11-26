#finding large number algorithm
nums = [2,4,6,1,3,9,3,5,6]

f_large = float("-inf")
s_large = float("-inf")

for i in range(0,len(nums)):
    if nums[i] > f_large:
        s_large = f_large
        f_large = nums[i]
    elif nums[i] > s_large:
        s_large = nums[i]

print(f"First largest number: {f_large}")
print(f"Second largest number {s_large}")
