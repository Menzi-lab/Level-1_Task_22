
# Task 22: SORT AND SEARCH

def bubble_sort(arr):
    for i in range(len(arr) - 1, -1, -1):
        for j in range(1,  i + 1):
            if arr[j - 1]  > arr[j]:
                #Swap the values
                arr[j - 1], arr[j] = arr[j], arr[j - 1]

    return arr

def merge(items, sections, temporary_storage):

    (start_1, end_1), (start_2, end_2) = sections
    i_1 = start_1
    i_2 = start_2   
    i_temp = 0
    while i_1 <= end_1 and i_2 <= end_2:
        if i_1 < end_1 or i_2 < end_2:
            if items[i_1] < items[i_2]:
                temporary_storage[i_temp] = items[i_1]
                i_1 += 1
            else:
                temporary_storage[i_temp] = items[i_2]
                i_2 += 1
            i_temp += 1 


        else:
            the_list[1_2] >= items[i_1]
            temporary_storage[i_temp] = items[i_2]
            i_2 += 1
        i_temp += 1


    elif i_1 <= end_1:
        for i in range(i_1, end_1):
            temporary_storage[i_temp] = items[i_1]
            

def merge_sort(items):

    n = len(items)
    temporary_storage = [None] * n
    size_of_subsections = 1
    while size_of_subsections  < n:
        for i in range(0, n, 2 * size_of_subsections):
            i1_start,i1_end = i, min(i + size_of_subsections, n)
            i2_start, i2_end = i1_end, min(i1_end + size_of_subsections, n)
            sections = [(i1_start, i1_end), (i2_start, i2_end)]
            merge(items, sections, temporary_storage)
        size_of_subsections *= 2


    return items
