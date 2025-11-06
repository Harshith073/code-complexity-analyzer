# Code Complexity Analyzer

A powerful Python CLI tool that analyzes codebases to report function complexity, line counts, and modularity statistics. Perfect for maintaining code quality and identifying areas that need refactoring.

## Features

- **Cyclomatic Complexity**: Calculate complexity metrics for all functions
- **Line Counting**: Track total lines, code lines, comments, and blank lines
- **Modularity Stats**: Analyze functions, classes, imports, and code structure
- **Multiple Output Formats**: Console output with visual indicators and JSON export
- **Directory Scanning**: Recursively analyze entire codebases
- **Complexity Warnings**: Identify functions exceeding complexity thresholds
- **Detailed Reports**: View function parameters, decorators, async functions, and more

## Installation

### From Source

```bash
git clone https://github.com/yourusername/code-complexity-analyzer.git
cd code-complexity-analyzer
pip install -e .
```

### Using pip (once published)

```bash
pip install code-complexity-analyzer
```

## Requirements

- Python 3.8 or higher
- radon >= 6.0.0

## Usage

### Basic Usage

Analyze a single Python file:
```bash
complexity-analyzer myfile.py
```

Analyze a directory:
```bash
complexity-analyzer src/
```

Analyze a directory non-recursively:
```bash
complexity-analyzer --no-recursive src/
```

### Advanced Options

Set a custom complexity threshold:
```bash
complexity-analyzer --threshold 15 src/
```

Export results to JSON:
```bash
complexity-analyzer --json results.json src/
```

Limit the number of functions displayed:
```bash
complexity-analyzer --max-functions 10 src/
```

Hide function details:
```bash
complexity-analyzer --no-functions src/
```

Hide class details:
```bash
complexity-analyzer --no-classes src/
```

Hide complexity warnings:
```bash
complexity-analyzer --no-warnings src/
```

### Command-Line Options

```
positional arguments:
  path                  Path to Python file or directory to analyze

optional arguments:
  -h, --help            show this help message and exit
  -r, --recursive       Recursively analyze directories (default: True)
  --no-recursive        Do not recursively analyze directories
  -t, --threshold N     Complexity threshold for warnings (default: 10)
  --json FILE           Export results to JSON file
  --max-functions N     Maximum number of functions to display
  --max-classes N       Maximum number of classes to display
  --no-functions        Do not display function details
  --no-classes          Do not display class details
  --no-warnings         Do not display complexity warnings
  -v, --version         show program's version number and exit
```

## Understanding the Output

### Code Statistics
- **Total Lines**: Total number of lines in the analyzed code
- **Code Lines**: Lines containing actual code
- **Comment Lines**: Lines with comments
- **Blank Lines**: Empty lines

### Modularity Metrics
- **Functions**: Number of function definitions
- **Classes**: Number of class definitions
- **Imports**: Number of import statements

### Complexity Metrics
- **Average Complexity**: Mean cyclomatic complexity across all functions
- **Max Complexity**: Highest complexity value found

### Complexity Indicators

The tool uses visual indicators to help quickly identify complexity levels:

- ✅ (Low): Complexity 1-5 - Simple, easy to maintain
- ⚠️ (Moderate): Complexity 6-10 - Acceptable, but monitor
- 🔶 (High): Complexity 11-20 - Consider refactoring
- 🔴 (Very High): Complexity 21+ - Refactoring recommended

## Example Output

```
======================================================================
  Analysis Results for: my_project/ (45 functions, 12 classes)
======================================================================

📊 Code Statistics
──────────────────────────────────────────────────────────────────────
  Total Lines:            2543
  Code Lines:             1876
  Comment Lines:           445
  Blank Lines:             222

🔧 Modularity Metrics
──────────────────────────────────────────────────────────────────────
  Functions:                45
  Classes:                  12
  Imports:                  87

⚡ Complexity Metrics
──────────────────────────────────────────────────────────────────────
  Average Complexity:      7.24
  Max Complexity:           18

🔍 Function Details
──────────────────────────────────────────────────────────────────────

  Function: process_complex_data
    Lines:      145-198 (53 LOC)
    Complexity: 18 🔶 (High)
    Parameters: 5

  Function: validate_input
    Lines:      89-115 (26 LOC)
    Complexity: 12 🔶 (High)
    Parameters: 3
    Decorators: staticmethod

⚠️  High Complexity Warnings (threshold: 10)
──────────────────────────────────────────────────────────────────────
  process_complex_data: complexity 18 at lines 145-198
  validate_input: complexity 12 at lines 89-115

  Found 2 function(s) exceeding threshold.
```

## Understanding Cyclomatic Complexity

Cyclomatic complexity measures the number of independent paths through code. It's calculated by counting:

- Decision points (if, elif, else)
- Loops (for, while)
- Boolean operators (and, or)
- Exception handlers (except)
- Comprehensions and ternary operators

**Guidelines:**
- **1-5**: Simple, easy to test and maintain
- **6-10**: Moderate complexity, acceptable
- **11-20**: High complexity, consider refactoring
- **21+**: Very high complexity, refactoring strongly recommended

## JSON Export Format

When using `--json`, the tool exports a structured JSON file:

```json
{
  "total_lines": 2543,
  "code_lines": 1876,
  "comment_lines": 445,
  "blank_lines": 222,
  "functions_count": 45,
  "classes_count": 12,
  "imports": 87,
  "avg_complexity": 7.24,
  "max_complexity": 18,
  "functions": [
    {
      "name": "process_data",
      "lines": "145-198",
      "loc": 53,
      "complexity": 18,
      "parameters": 5,
      "async": false
    }
  ],
  "classes": [
    {
      "name": "DataProcessor",
      "lines": "50-120",
      "methods": 8,
      "loc": 70,
      "base_classes": ["BaseProcessor"]
    }
  ]
}
```

## Use Cases

1. **Code Reviews**: Identify complex functions that need simplification
2. **Refactoring**: Find candidates for breaking down large functions
3. **Quality Gates**: Integrate into CI/CD to enforce complexity limits
4. **Technical Debt**: Track complexity metrics over time
5. **Onboarding**: Help new developers understand codebase structure

## Exit Codes

- `0`: Success, all functions below complexity threshold
- `1`: Warning, one or more functions exceed complexity threshold

This allows integration into CI/CD pipelines:

```bash
complexity-analyzer --threshold 15 src/ || echo "Complexity threshold exceeded!"
```

## Development

### Running Tests

```bash
pip install -e ".[dev]"
pytest
```

### Code Formatting

```bash
black src/
flake8 src/
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Author

Code Complexity Analyzer Contributors

## Changelog

### 0.1.0 (Initial Release)
- Cyclomatic complexity calculation
- Line counting (code, comments, blank)
- Function and class analysis
- Directory scanning with recursion
- JSON export
- Complexity warnings
- Visual indicators for complexity levels
