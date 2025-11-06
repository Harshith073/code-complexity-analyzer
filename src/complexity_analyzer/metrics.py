"""
Metrics calculation for code complexity analysis.
"""

import ast
from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class FunctionMetrics:
    """Metrics for a single function."""
    name: str
    line_start: int
    line_end: int
    lines_of_code: int
    complexity: int
    parameters: int
    returns: bool
    is_async: bool = False
    decorators: List[str] = field(default_factory=list)


@dataclass
class ClassMetrics:
    """Metrics for a single class."""
    name: str
    line_start: int
    line_end: int
    methods: int
    lines_of_code: int
    base_classes: List[str] = field(default_factory=list)
    decorators: List[str] = field(default_factory=list)


@dataclass
class ComplexityMetrics:
    """Overall complexity metrics for a file or codebase."""
    total_lines: int = 0
    code_lines: int = 0
    comment_lines: int = 0
    blank_lines: int = 0
    functions: List[FunctionMetrics] = field(default_factory=list)
    classes: List[ClassMetrics] = field(default_factory=list)
    imports: int = 0
    avg_complexity: float = 0.0
    max_complexity: int = 0

    def calculate_averages(self):
        """Calculate average metrics."""
        if self.functions:
            complexities = [f.complexity for f in self.functions]
            self.avg_complexity = sum(complexities) / len(complexities)
            self.max_complexity = max(complexities)

    def to_dict(self) -> Dict[str, Any]:
        """Convert metrics to dictionary."""
        return {
            'total_lines': self.total_lines,
            'code_lines': self.code_lines,
            'comment_lines': self.comment_lines,
            'blank_lines': self.blank_lines,
            'functions_count': len(self.functions),
            'classes_count': len(self.classes),
            'imports': self.imports,
            'avg_complexity': round(self.avg_complexity, 2),
            'max_complexity': self.max_complexity,
            'functions': [
                {
                    'name': f.name,
                    'lines': f'{f.line_start}-{f.line_end}',
                    'loc': f.lines_of_code,
                    'complexity': f.complexity,
                    'parameters': f.parameters,
                    'async': f.is_async,
                }
                for f in self.functions
            ],
            'classes': [
                {
                    'name': c.name,
                    'lines': f'{c.line_start}-{c.line_end}',
                    'methods': c.methods,
                    'loc': c.lines_of_code,
                    'base_classes': c.base_classes,
                }
                for c in self.classes
            ]
        }


class ComplexityVisitor(ast.NodeVisitor):
    """AST visitor to calculate cyclomatic complexity."""

    def __init__(self):
        self.complexity = 1  # Start at 1 for the function itself

    def visit_If(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_While(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_For(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_With(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_Assert(self, node):
        self.complexity += 1
        self.generic_visit(node)

    def visit_BoolOp(self, node):
        self.complexity += len(node.values) - 1
        self.generic_visit(node)

    def visit_comprehension(self, node):
        self.complexity += 1
        if node.ifs:
            self.complexity += len(node.ifs)
        self.generic_visit(node)


def calculate_complexity(node: ast.AST) -> int:
    """Calculate cyclomatic complexity for an AST node."""
    visitor = ComplexityVisitor()
    visitor.visit(node)
    return visitor.complexity
