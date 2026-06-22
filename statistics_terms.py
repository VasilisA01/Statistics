nums = input("Enter the nums separated by space: ")
choice = input("Enter 1 for mean, 2 for median, 3 for mode, 4 for range: ")
nums= list(map(float, nums.split()))
nums = sorted(nums)
print(nums)

###MEAN###
def mean(nums):
 my_sum = 0
 for item in nums:
  my_sum += item
 avg = my_sum // len(nums)
 print("Mean is:", avg)
	
###MEDIAN###
def median(nums):
 if len(nums) % 2 == 1:
  middle = nums[(len(nums)//2)]
  print("Median is:", middle)
 elif len(nums) % 2 == 0:
  mid_down = nums[(len(nums)//2)]
  mid_up = nums[(len(nums)//2)+1]
  mid_avg = (mid_down + mid_up)/2
  print("Median is:", mid_avg)

###MODE### 
frequency = {}

def mode(nums):
  for num in nums:
    if num in frequency:
      frequency[num] += 1
      num += 1
    else:
      frequency[num] = 1
      
    mode_num = max(frequency, key=frequency.get)
  #print(frequency)
  print("Mode is:", mode_num)

###RANGE###
def range(nums):
  range_num = max(nums) - min(nums)
  print("Range is:", range_num)

if choice == "1":
  mean(nums)
elif choice == "2":
  median(nums)
elif choice == "3":
  mode(nums)
elif choice == "4":
  range(nums)