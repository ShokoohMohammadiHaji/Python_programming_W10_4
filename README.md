[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/yasidRp_)

# W10_4

![Merge sort](merge1.png)

[Merge sort](https://en.wikipedia.org/wiki/Merge_sort) is a divide-and-conquer sorting algorithm that splits an array into smaller subarrays, recursively sorts them, and then merges them back together in sorted order. It is a very efficient sorting algorithm in terms of time and space complexity. It is also stable. One downside is that it is not sorting in-place, which means that it requires additional memory for merging.

![Sorting](merge2.gif)

The merge sort pseudocode example below describes important aspects of how to implement it.

```
function merge(left, right):
    result = empty array
    while left and right are not empty:
        if left[0] ≤ right[0]:  # Change to ≥ for descending order
            append left[0] to result
            remove left[0] from left
        else:
            append right[0] to result
            remove right[0] from right
    append remaining elements of left and right to result
    return result

function mergeSort(array):
    if size of array ≤ 1:
        return array
    mid = size of array // 2
    left = mergeSort(array[0:mid])
    right = mergeSort(array[mid:])
    return merge(left, right)
```

Expected interface for the algorithm:

```python
def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    return None

def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    # Sort PValues.
    # PAsc: in ascending order by default. False will sort in descending order.
    return None
```

Commands:

```
# Tab 1 - Insert dataset name 'A10_D10.txt' manually
python A10_T4.py

# Tab 2 - CLI Argument (sys.argv[1])
python A10_T4.py A10_D10.txt

# Tab 3 - CLI Argument (sys.argv[1])
python A10_T4.py A10_D100.txt
```

Example program runs:

**Run 1**

```
Program starting.
Insert filename: A10_D10.txt
Raw 'A10_D10.txt' -> 1000, 221, 392, 621, 47, 448, 163, 120, 197, 781
Ascending 'A10_D10.txt' -> 47, 120, 163, 197, 221, 392, 448, 621, 781, 1000
Descending 'A10_D10.txt' -> 1000, 781, 621, 448, 392, 221, 197, 163, 120, 47
```

**Run 2**

```
Program starting.
The filename 'A10_D10.txt' was passed via CLI.
Raw 'A10_D10.txt' -> 1000, 221, 392, 621, 47, 448, 163, 120, 197, 781
Ascending 'A10_D10.txt' -> 47, 120, 163, 197, 221, 392, 448, 621, 781, 1000
Descending 'A10_D10.txt' -> 1000, 781, 621, 448, 392, 221, 197, 163, 120, 47
```

**Run 3**

```
Program starting.
The filename 'A10_D100.txt' was passed via CLI.
Raw '