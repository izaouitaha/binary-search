
def binary_search(arr, target):
  
    left = 0
    
   
    right = len(arr) - 1

    while left <= right:
        
        mid = (left + right) // 2

        
        if arr[mid] == target:
            return True

    
        elif arr[mid] < target:
            left = mid + 1

       
        else:
            right = mid - 1


    return False


# Binary Search
print("1) Binary Search")
print(binary_search([1, 2, 3, 5, 8], 6))  # False
print(binary_search([1, 2, 3, 5, 8], 5))  # True



def power(a, b):
    # نحسب a أس b
    result = 1

    for i in range(b):
        result = result * a

    return result

print("\n2) Power")
print(power(3, 4))  # 81


def bubble_sort(arr):

    result = arr[:]
    n = len(result)

    
    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result


# Bubble Sort
print("\n3) Bubble Sort")
data1 = [29, 13, 22, 37, 52, 49, 46, 71, 56]
print(bubble_sort(data1))  # [13, 22, 29, 37, 46, 49, 52, 56, 71]

def merge_sort(arr):

    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2

    left_half = arr[:mid]
    right_half = arr[mid:]

    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)


    return merge(left_sorted, right_sorted)


def merge(left, right):
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


print("\n4) Merge Sort")
data2 = [29, 13, 22, 37, 52, 49, 46, 71, 56]
print(merge_sort(data2))  # [13, 22, 29, 37, 46, 49, 52, 56, 71]


def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]


    left = [x for x in arr if x < pivot]


    middle = [x for x in arr if x == pivot]


    right = [x for x in arr if x > pivot]


    return quick_sort(left) + middle + quick_sort(right)



print("\n5) Quick Sort")
data3 = [29, 13, 22, 37, 52, 49, 46, 71, 56]
print(quick_sort(data3))  # [13, 22, 29, 37, 46, 49, 52, 56, 71]