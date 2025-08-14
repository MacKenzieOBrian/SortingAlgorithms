from typing import List, Tuple, Callable, Any, Generator
import random

class SortingAlgorithm:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    def sort(self, data: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        """
        Generator that yields the current state of the array and the indices being compared/swapped
        """
        raise NotImplementedError("Subclasses must implement this method")

class BubbleSort(SortingAlgorithm):
    def __init__(self):
        super().__init__(
            name="Bubble Sort",
            description="A simple sorting algorithm that repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order."
        )
    
    def sort(self, data: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        n = len(data)
        for i in range(n):
            for j in range(0, n-i-1):
                # Yield the current state and the indices being compared
                yield data.copy(), (j, j+1)
                if data[j] > data[j+1]:
                    # Swap the elements
                    data[j], data[j+1] = data[j+1], data[j]
                    yield data.copy(), (j, j+1)

class InsertionSort(SortingAlgorithm):
    def __init__(self):
        super().__init__(
            name="Insertion Sort",
            description="Builds the final sorted array one item at a time by repeatedly taking the next element and inserting it into the correct position."
        )
    
    def sort(self, data: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        for i in range(1, len(data)):
            key = data[i]
            j = i - 1
            while j >= 0 and key < data[j]:
                data[j + 1] = data[j]
                yield data.copy(), (j, j+1)
                j -= 1
            data[j + 1] = key
            yield data.copy(), (j+1, i)

class SelectionSort(SortingAlgorithm):
    def __init__(self):
        super().__init__(
            name="Selection Sort",
            description="Repeatedly finds the minimum element from the unsorted part and puts it at the beginning."
        )
    
    def sort(self, data: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        for i in range(len(data)):
            min_idx = i
            for j in range(i+1, len(data)):
                yield data.copy(), (min_idx, j)
                if data[j] < data[min_idx]:
                    min_idx = j
            data[i], data[min_idx] = data[min_idx], data[i]
            yield data.copy(), (i, min_idx)

class QuickSort(SortingAlgorithm):
    def __init__(self):
        super().__init__(
            name="Quick Sort",
            description="A divide-and-conquer algorithm that selects a 'pivot' element and partitions the array around the pivot."
        )
    
    def sort(self, data: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        yield from self._quicksort(data.copy(), 0, len(data) - 1)
    
    def _quicksort(self, data: List[int], low: int, high: int) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        if low < high:
            # Get the partition index and generator
            partition_gen = self._partition(data, low, high)
            
            # First, yield all partition steps
            for step in partition_gen:
                yield step
            
            # The last yield from partition is the pivot index
            pivot_index = step[1][0]
            
            # Recursively sort elements before and after partition
            yield from self._quicksort(data, low, pivot_index - 1)
            yield from self._quicksort(data, pivot_index + 1, high)
    
    def _partition(self, data: List[int], low: int, high: int) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        pivot = data[high]
        i = low - 1
        
        for j in range(low, high):
            # Show comparison
            yield data.copy(), (j, high)
            if data[j] <= pivot:
                i += 1
                if i != j:
                    # Swap elements
                    data[i], data[j] = data[j], data[i]
                    # Show swap
                    yield data.copy(), (i, j)
        
        # Place pivot in correct position
        data[i + 1], data[high] = data[high], data[i + 1]
        # Show final pivot placement
        yield data.copy(), (i + 1, high)

class MergeSort(SortingAlgorithm):
    def __init__(self):
        super().__init__(
            name="Merge Sort",
            description="A divide-and-conquer algorithm that divides the array into halves, sorts them, and merges them back together."
        )
    
    def sort(self, data: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        # Create a copy to avoid modifying the original during merge
        arr = data.copy()
        yield from self._merge_sort(arr, 0, len(arr) - 1, data)
    
    def _merge_sort(self, arr: List[int], l: int, r: int, original: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        if l < r:
            m = (l + r) // 2
            yield from self._merge_sort(arr, l, m, original)
            yield from self._merge_sort(arr, m + 1, r, original)
            yield from self._merge(arr, l, m, r, original)
    
    def _merge(self, arr: List[int], l: int, m: int, r: int, original: List[int]) -> Generator[Tuple[List[int], Tuple[int, int]], None, None]:
        n1 = m - l + 1
        n2 = r - m
        
        L = arr[l:m+1]
        R = arr[m+1:r+1]
        
        i = j = 0
        k = l
        
        while i < n1 and j < n2:
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            original[k] = arr[k]
            yield original.copy(), (k, k)
            k += 1
        
        while i < n1:
            arr[k] = L[i]
            original[k] = arr[k]
            yield original.copy(), (k, k)
            i += 1
            k += 1
        
        while j < n2:
            arr[k] = R[j]
            original[k] = arr[k]
            yield original.copy(), (k, k)
            j += 1
            k += 1

def get_all_algorithms() -> List[SortingAlgorithm]:
    """Returns a list of all available sorting algorithms"""
    return [
        BubbleSort(),
        InsertionSort(),
        SelectionSort(),
        QuickSort(),
        MergeSort(),
    ]

def generate_random_data(size: int = 15, min_val: int = 1, max_val: int = 50) -> List[int]:
    """Generate a list of random integers"""
    return [random.randint(min_val, max_val) for _ in range(size)]