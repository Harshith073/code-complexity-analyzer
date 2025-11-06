"""
Report formatting for complexity analysis results.
"""

import json
from typing import Optional
from .metrics import ComplexityMetrics


class Reporter:
    """Formats and displays complexity metrics."""

    @staticmethod
    def print_summary(metrics: ComplexityMetrics, title: Optional[str] = None):
        """Print a summary of complexity metrics."""
        if title:
            print(f"\n{'=' * 70}")
            print(f"  {title}")
            print(f"{'=' * 70}\n")

        print("📊 Code Statistics")
        print(f"{'─' * 70}")
        print(f"  Total Lines:        {metrics.total_lines:>8}")
        print(f"  Code Lines:         {metrics.code_lines:>8}")
        print(f"  Comment Lines:      {metrics.comment_lines:>8}")
        print(f"  Blank Lines:        {metrics.blank_lines:>8}")
        print()

        print("🔧 Modularity Metrics")
        print(f"{'─' * 70}")
        print(f"  Functions:          {len(metrics.functions):>8}")
        print(f"  Classes:            {len(metrics.classes):>8}")
        print(f"  Imports:            {metrics.imports:>8}")
        print()

        if metrics.functions:
            print("⚡ Complexity Metrics")
            print(f"{'─' * 70}")
            print(f"  Average Complexity: {metrics.avg_complexity:>8.2f}")
            print(f"  Max Complexity:     {metrics.max_complexity:>8}")
            print()

    @staticmethod
    def print_functions(metrics: ComplexityMetrics, max_display: Optional[int] = None):
        """Print detailed function metrics."""
        if not metrics.functions:
            print("No functions found.\n")
            return

        print("🔍 Function Details")
        print(f"{'─' * 70}")

        # Sort by complexity (descending)
        sorted_functions = sorted(
            metrics.functions,
            key=lambda f: f.complexity,
            reverse=True
        )

        if max_display:
            sorted_functions = sorted_functions[:max_display]

        for func in sorted_functions:
            complexity_indicator = Reporter._get_complexity_indicator(func.complexity)
            async_marker = " [async]" if func.is_async else ""

            print(f"\n  Function: {func.name}{async_marker}")
            print(f"    Lines:      {func.line_start}-{func.line_end} ({func.lines_of_code} LOC)")
            print(f"    Complexity: {func.complexity} {complexity_indicator}")
            print(f"    Parameters: {func.parameters}")
            if func.decorators:
                print(f"    Decorators: {', '.join(func.decorators)}")

        print()

    @staticmethod
    def print_classes(metrics: ComplexityMetrics, max_display: Optional[int] = None):
        """Print detailed class metrics."""
        if not metrics.classes:
            print("No classes found.\n")
            return

        print("📦 Class Details")
        print(f"{'─' * 70}")

        classes = metrics.classes
        if max_display:
            classes = classes[:max_display]

        for cls in classes:
            print(f"\n  Class: {cls.name}")
            print(f"    Lines:   {cls.line_start}-{cls.line_end} ({cls.lines_of_code} LOC)")
            print(f"    Methods: {cls.methods}")
            if cls.base_classes:
                print(f"    Inherits: {', '.join(cls.base_classes)}")
            if cls.decorators:
                print(f"    Decorators: {', '.join(cls.decorators)}")

        print()

    @staticmethod
    def print_complexity_warnings(metrics: ComplexityMetrics, threshold: int = 10):
        """Print warnings for functions exceeding complexity threshold."""
        high_complexity = [
            f for f in metrics.functions
            if f.complexity > threshold
        ]

        if not high_complexity:
            print(f"✅ All functions are below complexity threshold ({threshold})\n")
            return

        print(f"⚠️  High Complexity Warnings (threshold: {threshold})")
        print(f"{'─' * 70}")

        for func in sorted(high_complexity, key=lambda f: f.complexity, reverse=True):
            print(f"  {func.name}: complexity {func.complexity} at lines {func.line_start}-{func.line_end}")

        print(f"\n  Found {len(high_complexity)} function(s) exceeding threshold.\n")

    @staticmethod
    def export_json(metrics: ComplexityMetrics, output_file: str):
        """Export metrics to JSON file."""
        data = metrics.to_dict()

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

        print(f"✅ Exported metrics to {output_file}\n")

    @staticmethod
    def _get_complexity_indicator(complexity: int) -> str:
        """Get a visual indicator for complexity level."""
        if complexity <= 5:
            return "✅ (Low)"
        elif complexity <= 10:
            return "⚠️  (Moderate)"
        elif complexity <= 20:
            return "🔶 (High)"
        else:
            return "🔴 (Very High)"
