import heapq

nums = [4, 10, 3, 5, 1]
heapq.heapify(nums)
total_cost = 0
step = 1
while  len(nums) > 1:
    min_elem = heapq.heappop(nums)
    next_min_elem = heapq.heappop(nums)
    new_elem  = min_elem+next_min_elem
    heapq.heappush(nums, new_elem)
    total_cost +=new_elem
    print(f"{step}. Об'єднуємо {min_elem} та {next_min_elem}") 
    print (f"Загальні витрати {total_cost}")
    print (nums)
    step +=1

