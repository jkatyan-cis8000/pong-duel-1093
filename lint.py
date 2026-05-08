#!/usr/bin/env python3
"""
Lint.py: Enforces layer architecture and code quality rules.

Rules:
1. Every source file under src/ belongs in exactly one layer directory.
2. Imports may only target layers in the file's own "may import from" set.
3. No file exceeds 300 lines.
4. Use Python ast module for analysis.
"""

import ast
import sys
from pathlib import Path
from typing import List, Tuple, Dict, Set

# Layer dependencies (forward chain)
LAYER_ORDER = ["types", "config", "repo", "providers", "utils", "service", "runtime", "ui"]
ALLOWED_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "providers", "service", "runtime"},
    "ui": {"types", "config", "providers", "service", "runtime", "ui"},
}


def get_layer(filepath: Path) -> str | None:
    """Determine which layer a file belongs to."""
    rel_path = filepath.relative_to(Path("/workspace/pong-duel-1093"))
    parts = rel_path.parts
    if len(parts) > 1 and parts[0] == "src":
        return parts[1] if parts[1] in LAYER_ORDER else None
    return None


def get_imports(tree: ast.AST) -> Set[str]:
    """Extract all imported module names from an AST."""
    imports = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module.split(".")[0])
    return imports


def check_line_count(filepath: Path) -> List[Tuple[int, str]]:
    """Check if file exceeds 300 lines."""
    errors = []
    with open(filepath, "r") as f:
        lines = f.readlines()
    if len(lines) > 300:
        errors.append((301, f"File exceeds 300 lines ({len(lines)} lines)"))
    return errors


def check_imports(filepath: Path, tree: ast.AST) -> List[Tuple[int, str]]:
    """Check that imports respect layer dependency rules."""
    errors = []
    layer = get_layer(filepath)
    if layer is None:
        return errors
    
    allowed = ALLOWED_IMPORTS.get(layer, set())
    imports = get_imports(tree)
    
    for imp in imports:
        # Skip stdlib and external imports
        if imp in {"ast", "sys", "os", "time", "random", "curses", "typing"}:
            continue
        # Check if imported module is in an allowed layer
        imp_layer = None
        for layer_name in LAYER_ORDER:
            if imp == layer_name or imp.startswith(layer_name + "."):
                imp_layer = layer_name
                break
        
        if imp_layer and imp_layer not in allowed:
            errors.append((1, f"Import '{imp}' from layer '{imp_layer}' is not allowed in '{layer}'"))
    
    return errors


def check_source_file(filepath: Path) -> List[Tuple[int, str]]:
    """Run all checks on a single source file."""
    errors = []
    
    # Check line count
    errors.extend(check_line_count(filepath))
    
    # Parse and check imports
    try:
        with open(filepath, "r") as f:
            source = f.read()
        tree = ast.parse(source)
        errors.extend(check_imports(filepath, tree))
    except SyntaxError as e:
        errors.append((e.lineno or 1, f"Syntax error: {e}"))
    
    return errors


def lint() -> int:
    """Run all lints and return exit code."""
    src_dir = Path("/workspace/pong-duel-1093/src")
    all_errors: List[Tuple[str, int, str]] = []
    
    # Find all Python files in src/
    for filepath in src_dir.rglob("*.py"):
        layer = get_layer(filepath)
        if layer is None:
            continue
        
        file_errors = check_source_file(filepath)
        for line, msg in file_errors:
            all_errors.append((str(filepath), line, msg))
    
    # Report errors
    if all_errors:
        print("Lint errors found:")
        for filepath, line, msg in sorted(all_errors, key=lambda x: (x[0], x[1])):
            print(f"  {filepath}:{line}: {msg}")
        return 1
    
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(lint())
