nums=[-8999,-3,-34,23,3]
greater=float("-inf")
for i in range(len(nums)):

    if greater<nums[i]:
        greater=nums[i]
print(f"Greater number is {greater}" )