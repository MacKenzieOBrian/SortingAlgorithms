import sys
import time
import random
from typing import List, Dict, Type, Any, Optional, Tuple, Set

from src.sorting import get_all_algorithms as get_sorting_algorithms, generate_random_data, SortingAlgorithm
from src.visualizer import SortingVisualizer

def clear_screen():
    """Clear the terminal screen"""
    print("\033[H\033[J", end="")

def display_header():
    """Display the application header"""
    header = """
    ╔══════════════════════════════════════════╗
    ║       SORTING ALGORITHM VISUALIZER       ║
    ╚══════════════════════════════════════════╝
    """
    print(header)

def display_main_menu() -> int:
    """Display the main menu and get user's choice"""
    print("\nMAIN MENU")
    print("1. Start Sorting Visualization")
    print("0. Exit")
    
    while True:
        try:
            choice = int(input("\nEnter your choice (0-1): "))
            if 0 <= choice <= 1:
                return choice
            print("Please enter a number between 0 and 1")
        except ValueError:
            print("Please enter a valid number")

def display_sorting_menu(algorithms: List[SortingAlgorithm]) -> int:
    """Display the sorting algorithms menu and get user's choice"""
    print("\nSORTING ALGORITHMS")
    for i, algo in enumerate(algorithms, 1):
        print(f"{i}. {algo.name}")
    
    print("\n0. Back to Main Menu")
    
    while True:
        try:
            choice = int(input("\nSelect an algorithm (0 to go back): "))
            if 0 <= choice <= len(algorithms):
                return choice
            print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

def get_array_input() -> List[int]:
    """Get array input from user or generate a random array"""
    print("\nArray options:")
    print("1. Generate a random array")
    print("2. Enter custom array")
    
    while True:
        try:
            choice = int(input("Choose an option (1-2): "))
            if choice == 1:
                size = int(input("Enter array size (5-50): "))
                size = max(5, min(50, size))  # Clamp between 5 and 50
                return generate_random_data(size=size, min_val=1, max_val=50)
            elif choice == 2:
                while True:
                    try:
                        custom_input = input("Enter numbers separated by spaces: ")
                        numbers = [int(x) for x in custom_input.split()]
                        if len(numbers) < 2:
                            print("Please enter at least 2 numbers.")
                            continue
                        return numbers
                    except ValueError:
                        print("Invalid input. Please enter numbers only.")
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

def get_speed() -> float:
    """Get visualization speed from user"""
    print("\nVisualization speed:")
    print("1. Slow")
    print("2. Medium")
    print("3. Fast")
    
    while True:
        try:
            choice = int(input("Choose speed (1-3): "))
            if choice == 1:
                return 0.5  # Slow
            elif choice == 2:
                return 0.1  # Medium
            elif choice == 3:
                return 0.01  # Fast
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

def show_algorithm_info(algorithm: SortingAlgorithm):
    """Display information about the selected algorithm"""
    clear_screen()
    print(f"\n{'-' * 50}")
    print(f"Algorithm: {algorithm.name}")
    print(f"{'-' * 50}")
    print(f"\nDescription:")
    print(algorithm.description)
    
    # Add algorithm complexity information
    print("\nTime Complexity:")
    print("- Best case: O(n log n) for most, O(n) for some")
    print("- Average case: O(n log n) for efficient ones, O(n²) for simpler ones")
    print("- Worst case: O(n²) for simpler ones, O(n log n) for efficient ones")
    
    print("\nSpace Complexity:")
    print("- Most: O(1) in-place, O(n) for some like Merge Sort")
    
    input("\nPress Enter to continue...")

def main_menu():
    """Display the main menu and handle user selection"""
    while True:
        clear_screen()
        display_header()
        
        choice = display_main_menu()
        
        if choice == 1:
            sorting_menu()
        elif choice == 0:
            print("\nThank you for using the Sorting Algorithm Visualizer!")
            sys.exit(0)

def sorting_menu():
    """Display the sorting algorithms menu"""
    while True:
        clear_screen()
        display_header()
        
        # Get all available algorithms
        algorithms = get_sorting_algorithms()
        
        # Display menu and get user choice
        choice = display_sorting_menu(algorithms)
        
        if choice == 0:
            return  # Go back to main menu
            
        selected_algorithm = algorithms[choice - 1]
        
        # Show algorithm info
        show_algorithm_info(selected_algorithm)
        
        # Get array input
        data = get_array_input()
        
        # Get visualization speed
        speed = get_speed()
        
        # Visualize the algorithm
        visualizer = SortingVisualizer(data=data, algorithm_name=selected_algorithm.name, speed=speed)
        visualizer.visualize_sorting(selected_algorithm.sort(data.copy()))
        
        # Wait for user to continue
        input("\nPress Enter to continue...")

def main():
    """Main function to run the application"""
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nExiting Algorithm Visualizer. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting Sorting Algorithm Visualizer. Goodbye!")
        sys.exit(0)