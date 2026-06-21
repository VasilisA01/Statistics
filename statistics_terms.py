nums = input("Enter the numbers separated by space: ")
nums= list(map(float, nums.split()))
nums = sorted(nums)
print(nums)

def mean(nums):
 my_sum = 0
 for item in nums:
  my_sum += item
 avg = my_sum / len(nums)
 print("Mean is:", avg)
	
def median(nums):
 if len(nums) % 2 == 1:
  middle = nums[(len(nums)//2)]
  print("Median is:", middle)
 elif len(nums) % 2 == 0:
  mid_down = nums[(len(nums)//2)]
  mid_up = nums[(len(nums)//2)+1]
  mid_avg = (mid_down + mid_up)/2
  print("Median is:", mid_avg)
	
mean(nums)
median(nums)