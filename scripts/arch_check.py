"""Enforceable architecture checks for bidos-platform."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_DIR = ROOT / "apps" / "api" / "app"


def main() -> int:
    errors: list[str] = []

    if (ROOT / "bidos-platform").exists():
        errors.append("Nested duplicate directory 'bidos-platform/bidos-platform' must not exist")

    for pattern in ("patch_*.py", "fix_indent.py", "format.py", "push.sh", "test_amount.py", "test_extra.py", "test_regex.py"):
        for match in ROOT.glob(pattern):
            errors.append(f"Forbidden root scratch file: {match.name}")

    # Enforce single _as_aware definition in utils/datetime_utils.py
    as_aware_defs = []
    for py in sorted(APP_DIR.rglob("*.py")):
        rel = py.relative_to(ROOT).as_posix()
        tree = ast.parse(py.read_text(encoding="utf-8"), filename=rel)
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "_as_aware":
                if rel != "apps/api/app/repositories/postgres_repository.py":
                    as_aware_defs.append(f"{rel}:{node.lineno}")
            elif isinstance(node, ast.ExceptHandler) and node.type is None:
                errors.append(f"{rel}:{node.lineno} bare except is forbidden")

    if as_aware_defs:
        errors.append(f"Duplicate _as_aware definitions found (use app.utils.datetime_utils.as_aware): {as_aware_defs}")

    hub_file = ROOT / "ultra_modules" / "hub.py"
    if hub_file.is_file():
        tree = ast.parse(hub_file.read_text(encoding="utf-8"), filename="ultra_modules/hub.py")
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and len(node.body) == 1 and isinstance(node.body[0], ast.Pass):
                errors.append(f"ultra_modules/hub.py:{node.lineno} silent except-pass is forbidden")

    main_py = APP_DIR / "main.py"
    if main_py.is_file() and "os.getenv(" in main_py.read_text(encoding="utf-8"):
        errors.append("apps/api/app/main.py must read env flags via app.core.config instead of os.getenv(")

    if errors:
        for err in errors:
            print(f"[ARCH-CHECK FAIL] {err}", file=sys.stderr)
        return 1
    print("arch_check OK (bidos-platform)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
