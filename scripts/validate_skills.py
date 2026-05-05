#!/usr/bin/env python3
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
INSTALLABLE_ROOT = ROOT / "skills"
OUT_OF_SCOPE_ROOT = ROOT / ".out-of-scope"
INSTALLABLE_BUCKETS = {"engineering", "productivity", "misc"}


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    try:
        _, frontmatter, _ = text.split("---", 2)
    except ValueError as exc:
        raise ValueError("unterminated YAML frontmatter") from exc

    data: dict[str, str] = {}
    for line in frontmatter.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def registry_entries() -> dict[str, dict[str, str]]:
    path = ROOT / "registry.yaml"
    if not path.exists():
        raise ValueError("registry.yaml is missing")

    entries: dict[str, dict[str, str]] = {}
    current: dict[str, str] | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("- name:"):
            name = stripped.split(":", 1)[1].strip().strip('"')
            current = {"name": name}
            entries[name] = current
        elif current is not None and ":" in stripped:
            key, value = stripped.split(":", 1)
            current[key.strip()] = value.strip().strip('"')
    return entries


def plugin_skills_root() -> Path:
    path = ROOT / ".codex-plugin" / "plugin.json"
    if not path.exists():
        raise ValueError(".codex-plugin/plugin.json is missing")

    data = json.loads(path.read_text(encoding="utf-8"))
    skills = data.get("skills")
    if not isinstance(skills, str) or not skills.startswith("./"):
        raise ValueError(".codex-plugin/plugin.json: skills must be a relative string path")
    return (ROOT / skills[2:]).resolve()


def find_skill_dirs() -> list[Path]:
    roots = [INSTALLABLE_ROOT, OUT_OF_SCOPE_ROOT]
    dirs: list[Path] = []
    for root in roots:
        if not root.exists():
            continue
        dirs.extend(path.parent for path in root.rglob("SKILL.md"))
    return sorted(dirs)


def file_contains(path: Path, text: str) -> bool:
    return path.exists() and text in path.read_text(encoding="utf-8")


def file_contains_any(path: Path, texts: list[str]) -> bool:
    if not path.exists():
        return False
    content = path.read_text(encoding="utf-8")
    return any(text in content for text in texts)


def main() -> int:
    errors: list[str] = []
    registry = registry_entries()
    try:
        plugin_root = plugin_skills_root()
    except (ValueError, json.JSONDecodeError) as exc:
        errors.append(str(exc))
        plugin_root = INSTALLABLE_ROOT.resolve()

    skill_dirs = find_skill_dirs()
    skill_names: set[str] = set()
    active_skill_dirs: list[Path] = []

    for skill_dir in sorted(skill_dirs):
        skill_path = skill_dir / "SKILL.md"
        relative_dir = skill_dir.relative_to(ROOT).as_posix()
        try:
            frontmatter = parse_frontmatter(skill_path)
        except ValueError as exc:
            errors.append(f"{skill_path.relative_to(ROOT)}: {exc}")
            continue

        name = frontmatter.get("name", "")
        description = frontmatter.get("description", "")
        skill_names.add(name)

        if not NAME_RE.match(skill_dir.name):
            errors.append(f"{skill_dir.name}: folder name must be lowercase kebab-case")
        if name != skill_dir.name:
            errors.append(f"{skill_path.relative_to(ROOT)}: name must match folder name")
        if not description:
            errors.append(f"{skill_path.relative_to(ROOT)}: description is required")
        entry = registry.get(name)
        if entry is None:
            errors.append(f"{skill_path.relative_to(ROOT)}: missing registry.yaml entry")
            continue

        if entry.get("path") != relative_dir:
            errors.append(f"registry.yaml: entry '{name}' path must be '{relative_dir}'")

        is_installable = skill_dir.resolve().is_relative_to(INSTALLABLE_ROOT.resolve())
        is_in_plugin_root = skill_dir.resolve().is_relative_to(plugin_root)
        if entry.get("status") == "active" and not is_installable:
            errors.append(f"{skill_path.relative_to(ROOT)}: active skills must live under skills/")
        if entry.get("status") == "active" and not is_in_plugin_root:
            errors.append(f"{skill_path.relative_to(ROOT)}: active skill is outside plugin skills root")
        if entry.get("status") != "active" and is_installable:
            errors.append(f"{skill_path.relative_to(ROOT)}: non-active skills must stay out of skills/")

        if is_installable:
            parts = skill_dir.relative_to(INSTALLABLE_ROOT).parts
            bucket = parts[0] if parts else ""
            if bucket not in INSTALLABLE_BUCKETS:
                errors.append(f"{skill_path.relative_to(ROOT)}: installable bucket '{bucket}' is not allowed")
            if entry.get("bucket") != bucket:
                errors.append(f"registry.yaml: entry '{name}' bucket must be '{bucket}'")

        if entry.get("status") == "active":
            active_skill_dirs.append(skill_dir)

    for name in sorted(set(registry) - skill_names):
        errors.append(f"registry.yaml: entry '{name}' has no matching skill folder")

    readme = ROOT / "README.md"
    for skill_dir in active_skill_dirs:
        name = skill_dir.name
        relative_skill = skill_dir.relative_to(ROOT).as_posix()
        skill_link = f"{relative_skill}/SKILL.md"
        if not file_contains_any(readme, [f"]({skill_link})", f"](./{skill_link})"]):
            errors.append(f"README.md: missing link to active skill '{name}'")

        bucket_readme = skill_dir.parent / "README.md"
        bucket_link = f"./{name}/SKILL.md"
        if not file_contains(bucket_readme, f"]({bucket_link})"):
            errors.append(f"{bucket_readme.relative_to(ROOT)}: missing link to active skill '{name}'")

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(skill_names)} skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
