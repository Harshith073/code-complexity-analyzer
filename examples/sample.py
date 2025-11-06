"""
Sample Python file for testing the complexity analyzer.
This file contains functions with varying complexity levels.
"""

import os
import sys
from typing import List, Optional


class DataProcessor:
    """A sample class for data processing."""

    def __init__(self, data: List[int]):
        self.data = data
        self.processed = False

    def simple_method(self) -> int:
        """A simple method with low complexity."""
        return len(self.data)

    def moderate_method(self, threshold: int) -> List[int]:
        """A method with moderate complexity."""
        result = []
        for item in self.data:
            if item > threshold:
                result.append(item * 2)
            elif item < 0:
                result.append(0)
            else:
                result.append(item)
        return result

    def complex_method(self, min_val: int, max_val: int,
                       apply_transform: bool = True) -> dict:
        """A method with high complexity."""
        result = {
            'valid': [],
            'invalid': [],
            'transformed': []
        }

        for item in self.data:
            # Validate range
            if item < min_val:
                result['invalid'].append(item)
                continue
            elif item > max_val:
                result['invalid'].append(item)
                continue

            # Process valid items
            result['valid'].append(item)

            # Apply transformations
            if apply_transform:
                if item % 2 == 0:
                    transformed = item * 2
                elif item % 3 == 0:
                    transformed = item * 3
                elif item % 5 == 0:
                    transformed = item * 5
                else:
                    transformed = item + 1

                if transformed > 100:
                    result['transformed'].append(transformed // 2)
                elif transformed > 50:
                    result['transformed'].append(transformed)
                else:
                    result['transformed'].append(transformed * 1.5)

        return result


def simple_function(x: int) -> int:
    """A very simple function."""
    return x * 2


def moderate_function(numbers: List[int], target: int) -> Optional[int]:
    """A function with moderate complexity."""
    for i, num in enumerate(numbers):
        if num == target:
            return i
        elif num > target and i > 0:
            return i - 1
    return None


def complex_function(data: List[dict], filters: dict,
                     sort_key: str = 'value') -> List[dict]:
    """
    A complex function with multiple branches and loops.
    This demonstrates high cyclomatic complexity.
    """
    filtered_data = []

    # Apply filters
    for item in data:
        include = True

        # Check each filter
        for key, value in filters.items():
            if key not in item:
                include = False
                break

            if isinstance(value, (list, tuple)):
                if item[key] not in value:
                    include = False
                    break
            elif isinstance(value, dict):
                if 'min' in value and item[key] < value['min']:
                    include = False
                    break
                if 'max' in value and item[key] > value['max']:
                    include = False
                    break
            else:
                if item[key] != value:
                    include = False
                    break

        if include:
            filtered_data.append(item)

    # Sort data
    if sort_key in filtered_data[0] if filtered_data else False:
        try:
            filtered_data.sort(key=lambda x: x[sort_key])
        except (KeyError, TypeError):
            pass

    return filtered_data


async def async_function(items: List[str]) -> List[str]:
    """An async function example."""
    result = []
    for item in items:
        if item.startswith('a'):
            result.append(item.upper())
        else:
            result.append(item.lower())
    return result


@staticmethod
def decorated_function(value: int) -> bool:
    """A decorated function."""
    return value > 0


if __name__ == '__main__':
    # Simple test code
    processor = DataProcessor([1, 2, 3, 4, 5])
    print(processor.simple_method())
