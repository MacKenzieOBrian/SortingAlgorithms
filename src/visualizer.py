import os
import time
import sys
from typing import List, Tuple, Generator, Optional
from termcolor import colored

class SortingVisualizer:
    def __init__(self, data: List[int], algorithm_name: str, speed: float = 0.1):
        self.data = data.copy()
        self.algorithm_name = algorithm_name
        self.speed = speed
        self.comparisons = 0
        self.swaps = 0
        self.iterations = 0
        self.start_time = time.time()
        
        # Calculate terminal dimensions
        self.terminal_width = self._get_terminal_width()
        self.max_value = max(data) if data else 1
        self.min_value = min(data) if data else 0
        self.range_value = max(1, self.max_value - self.min_value)
    
    def _get_terminal_width(self) -> int:
        """Get the width of the terminal, default to 80 if can't be determined"""
        try:
            return os.get_terminal_size().columns - 10  # Leave some margin
        except (AttributeError, OSError):
            return 70
    
    def _clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def _format_bar(self, value: int, max_width: int, is_highlighted: bool = False, 
                   is_compared: bool = False, is_pivot: bool = False) -> str:
        """Format a single bar in the visualization"""
        # Calculate the width of the bar based on the value
        bar_width = max(1, int((value - self.min_value) / self.range_value * max_width))
        
        # Create the bar string
        bar = '█' * bar_width
        
        # Apply colors based on the state
        if is_pivot:
            return colored(bar, 'yellow', attrs=['bold'])
        elif is_compared:
            return colored(bar, 'red', attrs=['bold'])
        elif is_highlighted:
            return colored(bar, 'green')
        else:
            return colored(bar, 'cyan')
    
    def _display_stats(self, current_indices: Optional[Tuple[int, int]] = None):
        """Display the current statistics"""
        elapsed = time.time() - self.start_time
        
        stats = [
            f"Algorithm: {self.algorithm_name}",
            f"Comparisons: {self.comparisons}",
            f"Swaps: {self.swaps}",
            f"Iterations: {self.iterations}",
            f"Time: {elapsed:.2f}s"
        ]
        
        if current_indices:
            i, j = current_indices
            if i < len(self.data) and j < len(self.data):
                stats.append(f"Comparing: {self.data[i]} and {self.data[j]}")
        
        print(" | ".join(stats))
    
    def _display_data(self, current_indices: Optional[Tuple[int, int]] = None, pivot_idx: Optional[int] = None):
        """Display the current state of the data"""
        # Clear the screen
        self._clear_screen()
        
        # Calculate the maximum width for the bars
        max_bar_width = min(50, self.terminal_width - 20)
        
        # Display the algorithm name and stats
        self._display_stats(current_indices)
        print("-" * self.terminal_width)
        
        # Display each element as a bar
        for idx, value in enumerate(self.data):
            is_highlighted = idx in current_indices if current_indices else False
            is_compared = (current_indices and (idx in current_indices)) or (idx == pivot_idx)
            is_pivot = idx == pivot_idx
            
            bar = self._format_bar(
                value, 
                max_bar_width,
                is_highlighted=is_highlighted,
                is_compared=is_compared,
                is_pivot=is_pivot
            )
            
            # Add the value at the end of the bar
            print(f"{idx:3d}: {bar} {value}")
        
        # Add some space at the bottom
        print("\n" + "=" * self.terminal_width)
    
    def update(self, new_data: List[int], current_indices: Optional[Tuple[int, int]] = None, 
              pivot_idx: Optional[int] = None) -> None:
        """Update the visualization with new data"""
        self.iterations += 1
        self.data = new_data.copy()
        
        # Update comparison and swap counts
        if current_indices and len(current_indices) == 2:
            i, j = current_indices
            if i < len(self.data) and j < len(self.data):
                self.comparisons += 1
                if self.data[i] > self.data[j]:
                    self.swaps += 1
        
        # Update the display
        self._display_data(current_indices, pivot_idx)
        
        # Control the speed of visualization
        time.sleep(self.speed)
    
    def visualize_sorting(self, sort_generator: Generator[Tuple[List[int], Tuple[int, int]], None, None]) -> None:
        """Visualize the sorting process"""
        try:
            for step in sort_generator:
                if len(step) == 2 and isinstance(step[0], list) and isinstance(step[1], tuple):
                    data, indices = step
                    self.update(data, indices)
                else:
                    # Handle other yield formats if needed
                    pass
        except StopIteration:
            pass
        
        # Final display with all elements in place
        self._display_data()
        print("\n" + colored("Sorting completed!", 'green', attrs=['bold']))
        print(f"Total comparisons: {self.comparisons}")
        print(f"Total swaps: {self.swaps}")
        print(f"Total iterations: {self.iterations}")
        print(f"Total time: {time.time() - self.start_time:.2f} seconds")