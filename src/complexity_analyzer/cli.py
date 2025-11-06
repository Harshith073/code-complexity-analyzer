"""
Command-line interface for code complexity analyzer.
"""

import argparse
import sys
from pathlib import Path

from .analyzer import CodeAnalyzer
from .reporter import Reporter
from . import __version__


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog='complexity-analyzer',
        description='Analyze Python code complexity, line counts, and modularity',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze a single file
  complexity-analyzer myfile.py

  # Analyze a directory recursively
  complexity-analyzer src/

  # Analyze with complexity warnings (threshold: 15)
  complexity-analyzer --threshold 15 src/

  # Export results to JSON
  complexity-analyzer --json output.json src/

  # Show only top 10 most complex functions
  complexity-analyzer --max-functions 10 src/

  # Analyze without showing function details
  complexity-analyzer --no-functions src/
        """
    )

    parser.add_argument(
        'path',
        type=str,
        help='Path to Python file or directory to analyze'
    )

    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        default=True,
        help='Recursively analyze directories (default: True)'
    )

    parser.add_argument(
        '--no-recursive',
        dest='recursive',
        action='store_false',
        help='Do not recursively analyze directories'
    )

    parser.add_argument(
        '-t', '--threshold',
        type=int,
        default=10,
        help='Complexity threshold for warnings (default: 10)'
    )

    parser.add_argument(
        '--json',
        type=str,
        metavar='FILE',
        help='Export results to JSON file'
    )

    parser.add_argument(
        '--max-functions',
        type=int,
        metavar='N',
        help='Maximum number of functions to display'
    )

    parser.add_argument(
        '--max-classes',
        type=int,
        metavar='N',
        help='Maximum number of classes to display'
    )

    parser.add_argument(
        '--no-functions',
        action='store_true',
        help='Do not display function details'
    )

    parser.add_argument(
        '--no-classes',
        action='store_true',
        help='Do not display class details'
    )

    parser.add_argument(
        '--no-warnings',
        action='store_true',
        help='Do not display complexity warnings'
    )

    parser.add_argument(
        '-v', '--version',
        action='version',
        version=f'%(prog)s {__version__}'
    )

    args = parser.parse_args()

    # Validate path
    path = Path(args.path)
    if not path.exists():
        print(f"Error: Path does not exist: {args.path}", file=sys.stderr)
        sys.exit(1)

    # Create analyzer
    analyzer = CodeAnalyzer()

    # Analyze
    try:
        if path.is_file():
            if not path.suffix == '.py':
                print(f"Error: Not a Python file: {args.path}", file=sys.stderr)
                sys.exit(1)
            metrics = analyzer.analyze_file(path)
            title = f"Analysis Results for: {path.name}"
        else:
            metrics = analyzer.analyze_directory(path, recursive=args.recursive)
            title = f"Analysis Results for: {path.name}/ ({len(metrics.functions)} functions, {len(metrics.classes)} classes)"

    except Exception as e:
        print(f"Error during analysis: {e}", file=sys.stderr)
        sys.exit(1)

    # Display results
    Reporter.print_summary(metrics, title=title)

    if not args.no_functions:
        Reporter.print_functions(metrics, max_display=args.max_functions)

    if not args.no_classes:
        Reporter.print_classes(metrics, max_display=args.max_classes)

    if not args.no_warnings:
        Reporter.print_complexity_warnings(metrics, threshold=args.threshold)

    # Export to JSON if requested
    if args.json:
        try:
            Reporter.export_json(metrics, args.json)
        except Exception as e:
            print(f"Error exporting to JSON: {e}", file=sys.stderr)
            sys.exit(1)

    # Exit with warning code if high complexity found
    high_complexity_count = sum(
        1 for f in metrics.functions
        if f.complexity > args.threshold
    )

    if high_complexity_count > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
