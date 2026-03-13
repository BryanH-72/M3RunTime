from search_algorithms import recursive_binary_search, iterative_binary_search, sequential_search

arr = [3,5,8,12,14,18,21]
arr.sort()

target1 = 12
target2 = 9

print(recursive_binary_search(arr,target1,0,len(arr)-1))
print(iterative_binary_search(arr,target1))
print(sequential_search(arr,target1))

print(recursive_binary_search(arr,target2,0,len(arr)-1))
print(iterative_binary_search(arr,target2))
print(sequential_search(arr,target2))