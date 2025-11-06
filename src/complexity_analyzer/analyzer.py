"""
Core code analyzer using AST parsing.
"""

import ast
import os
from pathlib import Path
from typing import List, Optional, Union

from .metrics import (
    ComplexityMetrics,
    FunctionMetrics,
    ClassMetrics,
    calculate_complexity
)


class CodeAnalyzer:
    """Analyzes Python code files for complexity and other metrics."""

    def __init__(self):
        self.metrics = ComplexityMetrics()

    def analyze_file(self, file_path: Union[str, Path]) -> ComplexityMetrics:
        """
        Analyze a single Python file.

        Args:
            file_path: Path to the Python file

        Returns:
            ComplexityMetrics object with analysis results
        """
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if not file_path.suffix == '.py':
            raise ValueError(f"Not a Python file: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        return self.analyze_code(content, str(file_path))

    def analyze_code(self, code: str, filename: str = "<string>") -> ComplexityMetrics:
        """
        Analyze Python code string.

        Args:
            code: Python source code as string
            filename: Optional filename for error reporting

        Returns:
            ComplexityMetrics object with analysis results
        """
        metrics = ComplexityMetrics()

        # Count lines
        lines = code.split('\n')
        metrics.total_lines = len(lines)

        for line in lines:
            stripped = line.strip()
            if not stripped:
                metrics.blank_lines += 1
            elif stripped.startswith('#'):
                metrics.comment_lines += 1
            else:
                metrics.code_lines += 1
                if '#' in stripped:
                    metrics.comment_lines += 1

        # Parse AST
        try:
            tree = ast.parse(code, filename)
        except SyntaxError as e:
            raise ValueError(f"Syntax error in {filename}: {e}")

        # Analyze AST
        self._analyze_ast(tree, metrics)
        metrics.calculate_averages()

        return metrics

    def analyze_directory(
        self,
        directory: Union[str, Path],
        recursive: bool = True,
        exclude_patterns: Optional[List[str]] = None
    ) -> ComplexityMetrics:
        """
        Analyze all Python files in a directory.

        Args:
            directory: Path to directory
            recursive: Whether to search recursively
            exclude_patterns: List of patterns to exclude

        Returns:
            Aggregated ComplexityMetrics for all files
        """
        directory = Path(directory)
        exclude_patterns = exclude_patterns or ['__pycache__', '.git', 'venv', 'env']

        if not directory.exists():
            raise FileNotFoundError(f"Directory not found: {directory}")

        aggregated = ComplexityMetrics()
        pattern = '**/*.py' if recursive else '*.py'

        for py_file in directory.glob(pattern):
            # Check if file should be excluded
            if any(exclude in str(py_file) for exclude in exclude_patterns):
                continue

            try:
                file_metrics = self.analyze_file(py_file)
                self._aggregate_metrics(aggregated, file_metrics)
            except Exception as e:
                print(f"Warning: Could not analyze {py_file}: {e}")

        aggregated.calculate_averages()
        return aggregated

    def _analyze_ast(self, tree: ast.AST, metrics: ComplexityMetrics):
        """Analyze AST and populate metrics."""
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                metrics.imports += 1
            elif isinstance(node, ast.FunctionDef) or isinstance(node, ast.AsyncFunctionDef):
                func_metrics = self._analyze_function(node)
                metrics.functions.append(func_metrics)
            elif isinstance(node, ast.ClassDef):
                class_metrics = self._analyze_class(node)
                metrics.classes.append(class_metrics)

    def _analyze_function(
        self,
        node: Union[ast.FunctionDef, ast.AsyncFunctionDef]
    ) -> FunctionMetrics:
        """Analyze a function definition."""
        complexity = calculate_complexity(node)

        # Count parameters
        params = len(node.args.args)
        if node.args.vararg:
            params += 1
        if node.args.kwarg:
            params += 1

        # Check for return statement
        has_return = any(isinstance(n, ast.Return) for n in ast.walk(node))

        # Get decorators
        decorators = [self._get_decorator_name(d) for d in node.decorator_list]

        # Calculate lines of code for function
        line_start = node.lineno
        line_end = node.end_lineno or line_start
        loc = line_end - line_start + 1

        return FunctionMetrics(
            name=node.name,
            line_start=line_start,
            line_end=line_end,
            lines_of_code=loc,
            complexity=complexity,
            parameters=params,
            returns=has_return,
            is_async=isinstance(node, ast.AsyncFunctionDef),
            decorators=decorators
        )

    def _analyze_class(self, node: ast.ClassDef) -> ClassMetrics:
        """Analyze a class definition."""
        # Count methods
        methods = sum(
            1 for n in node.body
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
        )

        # Get base classes
        base_classes = []
        for base in node.bases:
            if isinstance(base, ast.Name):
                base_classes.append(base.id)
            elif isinstance(base, ast.Attribute):
                base_classes.append(f"{base.value.id}.{base.attr}")  # type: ignore

        # Get decorators
        decorators = [self._get_decorator_name(d) for d in node.decorator_list]

        # Calculate lines of code
        line_start = node.lineno
        line_end = node.end_lineno or line_start
        loc = line_end - line_start + 1

        return ClassMetrics(
            name=node.name,
            line_start=line_start,
            line_end=line_end,
            methods=methods,
            lines_of_code=loc,
            base_classes=base_classes,
            decorators=decorators
        )

    def _get_decorator_name(self, decorator: ast.expr) -> str:
        """Extract decorator name from AST node."""
        if isinstance(decorator, ast.Name):
            return decorator.id
        elif isinstance(decorator, ast.Call):
            if isinstance(decorator.func, ast.Name):
                return decorator.func.id
            elif isinstance(decorator.func, ast.Attribute):
                return decorator.func.attr
        elif isinstance(decorator, ast.Attribute):
            return decorator.attr
        return str(decorator)

    def _aggregate_metrics(self, target: ComplexityMetrics, source: ComplexityMetrics):
        """Aggregate metrics from source into target."""
        target.total_lines += source.total_lines
        target.code_lines += source.code_lines
        target.comment_lines += source.comment_lines
        target.blank_lines += source.blank_lines
        target.imports += source.imports
        target.functions.extend(source.functions)
        target.classes.extend(source.classes)
