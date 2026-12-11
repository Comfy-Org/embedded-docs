#!/usr/bin/env python3
"""
Update parameter names in documentation to match frontend translations
Uses node_translations.json exported from frontend nodeDefs

The translations file is refreshed from GitHub (Comfy-Org/ComfyUI_frontend)
when it is missing or older than TRANSLATIONS_MAX_AGE_HOURS, so param
localization does not depend on a local frontend checkout being up to date.
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

import runtime  # noqa: F401
from lib.frontend_source import fetch_remote_translations, save_translations
from lib.paths import NODE_TRANSLATIONS, embedded_docs_dir, load_dotenv

load_dotenv()

DOCS_ROOT = embedded_docs_dir().resolve()
TRANSLATIONS_FILE = NODE_TRANSLATIONS

# Refresh the translations file from GitHub when older than this (hours)
TRANSLATIONS_MAX_AGE_HOURS = 12

# Supported languages
SUPPORTED_LANGS = ['zh', 'zh-TW', 'es', 'fr', 'ja', 'ko', 'ru', 'ar', 'tr', 'pt-BR', 'fa', 'de', 'he', 'it']

# The shared node_translations.json is also consumed by lib/doc_title.py,
# which relies on the English display_name as fallback. Always include 'en'
# when (re)writing the file, even though this script only updates non-en docs.
FETCH_LANGS = ['en'] + SUPPORTED_LANGS

def load_frontend_translations(force_refresh=False, persist=True):
    """Load frontend translations from exported JSON, refreshing from GitHub
    if the file is missing or stale (older than TRANSLATIONS_MAX_AGE_HOURS).

    With ``persist=False`` (dry-run), a refresh still fetches and merges in
    memory but never writes the cache file — a dry run must stay dry."""
    stale = False
    if not TRANSLATIONS_FILE.exists():
        print(f"ℹ️  {TRANSLATIONS_FILE} not found")
        stale = True
    else:
        age_h = (time.time() - TRANSLATIONS_FILE.stat().st_mtime) / 3600
        if age_h > TRANSLATIONS_MAX_AGE_HOURS:
            print(f"ℹ️  Translations file is {age_h:.1f}h old (max {TRANSLATIONS_MAX_AGE_HOURS}h); refreshing from GitHub")
            stale = True

    if stale or force_refresh:
        print("📡 Fetching frontend translations from GitHub (Comfy-Org/ComfyUI_frontend@master)...")
        data = fetch_remote_translations(FETCH_LANGS)
        if any(data.values()):
            if persist:
                # Merge over the existing file (atomic write) so languages whose
                # fetch failed and keys not managed here are preserved.
                merged = save_translations(TRANSLATIONS_FILE, data)
                print(f"✓ Refreshed {TRANSLATIONS_FILE} from GitHub")
                return merged
            # Dry-run: merge in memory only, never touch the cache file
            merged = {}
            if TRANSLATIONS_FILE.exists():
                try:
                    with open(TRANSLATIONS_FILE, 'r', encoding='utf-8') as f:
                        merged = json.load(f)
                except (json.JSONDecodeError, OSError):
                    merged = {}
            for lang, lang_data in data.items():
                if lang_data:
                    merged[lang] = lang_data
            print("✓ Fetched translations from GitHub (in-memory only, dry-run)")
            return merged
        # Fetch failed: fall back to existing file
        if TRANSLATIONS_FILE.exists():
            print("⚠️  GitHub fetch failed; using existing local translations file")
        else:
            print("❌ Error: no translations available (GitHub fetch failed and no local file)")
            print("   Please run: python sync_frontend_translations.py --export")
            sys.exit(1)

    with open(TRANSLATIONS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_table_rows(content, table_type='inputs'):
    """Extract rows from Inputs or Outputs table"""
    # Find the table section
    if table_type == 'inputs':
        pattern = r'##\s+(?:输入|輸入|入力|입력|Входы|Entradas|Entrées|Eingaben|קלטים|Ingressi|Inputs|Input|المدخلات|Girdiler|ورودی‌ها)\s*\n\n(.*?)(?=\n##|\Z)'
    else:
        pattern = r'##\s+(?:输出|輸出|出力|출력|Выходы|Выходные параметры|Salidas|Sorties|Saídas|Ausgaben|פלטים|Uscite|Outputs|Output|المخرجات|Çıktılar|خروجی‌ها)\s*\n\n(.*?)(?=\n##|\Z)'
    
    match = re.search(pattern, content, re.DOTALL)
    if not match:
        return None, None
    
    table_section = match.group(1)
    table_start = match.start(1)
    
    # Extract table lines
    lines = table_section.strip().split('\n')
    if len(lines) < 3:  # Must have header, separator, and at least one row
        return None, None
    
    return lines, table_start

INPUTS_SECTION_RE = re.compile(
    r'^##\s+(?:输入|輸入|入力|입력|Входы|Entradas|Entrées|Eingaben|קלטים|Ingressi|Inputs|Input|'
    r'المدخلات|Girdiler|ورودی‌ها)')
# Russian pages write the Outputs heading as "## Выходные параметры" as well as
# "## Выходы"; both must open the section, otherwise the output-name repair
# silently skips those files.
OUTPUTS_SECTION_RE = re.compile(
    r'^##\s+(?:输出|輸出|出力|출력|Выходы|Выходные параметры|Salidas|Sorties|Saídas|Ausgaben|'
    r'פלטים|Uscite|Outputs|Output|المخرجات|Çıktılar|خروجی‌ها)')
H2_ONLY_RE = re.compile(r'^##(?!\s*#)')


def build_rename_map(node_name, lang, frontend_translations):
    """{schema_key: frontend display name} for a node and language."""
    node_trans = (frontend_translations.get(lang) or {}).get(node_name) or {}
    renames = {}
    for param_name, param_data in (node_trans.get('inputs') or {}).items():
        if not isinstance(param_data, dict):
            continue
        frontend_name = param_data.get('name', '')
        if frontend_name and frontend_name != param_name:
            renames[param_name] = frontend_name
    return renames


def apply_frontend_param_names(content, node_name, lang, frontend_translations):
    """Rename Inputs-table parameters to the frontend display names, in content.

    The translation prompt tells the model to keep parameter names in English, so
    every retranslation flattens localized names back to the schema key. Running
    this right after translation is what keeps the first column matching the
    frontend (PR #146). Returns (content, renames_applied).
    """
    renames = build_rename_map(node_name, lang, frontend_translations)
    if not renames:
        return content, []
    lines = content.split('\n')
    in_inputs = False
    applied = []
    for i, line in enumerate(lines):
        if INPUTS_SECTION_RE.match(line):
            in_inputs = True
            continue
        if H2_ONLY_RE.match(line):
            in_inputs = False
            continue
        if not (in_inputs and line.strip().startswith('|')):
            continue
        for param_name, frontend_name in renames.items():
            updated = update_parameter_name_in_row(line, param_name, frontend_name)
            if updated != line:
                lines[i] = updated
                line = updated
                applied.append(f'{param_name} -> {frontend_name}')
                break
    return '\n'.join(lines), applied


def update_parameter_name_in_row(row, old_param_name, new_param_name):
    """Update parameter name in a table row while preserving backticks and structure"""
    # DynamicCombo sub-params: frontend key uses underscores (model_aspect_ratio),
    # docs may write dot form with prefix separator (model.aspect_ratio) or full
    # dot form (model.aspect.ratio). Try all variants.
    variants = [
        old_param_name,
        old_param_name.replace("_", ".", 1),
        old_param_name.replace("_", "."),
    ]
    for v in variants:
        pattern = rf'\|\s*`{re.escape(v)}`\s*\|'
        if re.search(pattern, row):
            return re.sub(pattern, f'| `{new_param_name}` |', row)
    return row

def update_doc_with_translations(doc_file, node_name, lang, frontend_translations, dry_run=False):
    """Update a documentation file with frontend translations.

    When ``dry_run`` is True, compute changes but never write to disk.
    """
    
    # Get translations for this node and language
    if lang not in frontend_translations:
        return False, "Language not in translations"
    
    if node_name not in frontend_translations[lang]:
        return False, "Node not in frontend translations"
    
    node_trans = frontend_translations[lang][node_name]
    
    # Read current documentation
    with open(doc_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes_made = []
    
    # Update input parameter names, restricted to the Inputs table so
    # same-named rows in Outputs or other tables are not touched.
    if 'inputs' in node_trans:
        renames = {}
        for param_name, param_data in node_trans['inputs'].items():
            if not isinstance(param_data, dict):
                continue
            frontend_name = param_data.get('name', '')
            if frontend_name and frontend_name != param_name:
                renames[param_name] = frontend_name
        if renames:
            lines = content.split('\n')
            in_input_section = False
            for i, line in enumerate(lines):
                # Detect if we're in the Inputs section.
                # Only H2 (## X) opens/closes a section; H3 (### X) subheadings
                # like "### Common Inputs" must NOT close it.
                if INPUTS_SECTION_RE.match(line):
                    in_input_section = True
                    continue
                elif H2_ONLY_RE.match(line):
                    in_input_section = False
                    continue
                if not (in_input_section and line.strip().startswith('|')):
                    continue
                for param_name, frontend_name in renames.items():
                    updated = update_parameter_name_in_row(line, param_name, frontend_name)
                    if updated != line:
                        lines[i] = updated
                        line = updated
                        changes_made.append(f"[Input] {param_name} → {frontend_name}")
                        break
            content = '\n'.join(lines)
    
    # Update output parameter names
    # ENABLED 2026-12-10: AGENTS.md "Output names in Outputs table" requires the
    # frontend name per language (node_translations.json, outputs.<index>.name) so
    # the page matches the label users see; technical identifiers stay English
    # because the frontend has no entry for them. The 2026-09-13 disable predates
    # that rule and every retranslation silently flattened localized output names
    # back to the English identifier (CodeRabbit caught it on zh/pt-BR/fa).
    if 'outputs' in node_trans:
        lines = content.split('\n')
        in_output_section = False
        output_row_index = 0  # Track which output row we're on (0-indexed)
        
        for i, line in enumerate(lines):
            # Detect if we're in the Outputs section
            if OUTPUTS_SECTION_RE.match(line):
                in_output_section = True
                output_row_index = 0
                continue
            elif H2_ONLY_RE.match(line):
                in_output_section = False
                continue
            
            # Update output names in the table (skip header and separator rows)
            if in_output_section and line.strip().startswith('|'):
                # Skip table header and separator
                if '---' in line:
                    continue
            
                # Skip any row where the first column doesn't have a backtick (header in any language)
                if not re.match(r'\|\s*`', line):
                    continue
                
                # This is an actual data row
                output_idx_str = str(output_row_index)
                if output_idx_str in node_trans['outputs']:
                    output_data = node_trans['outputs'][output_idx_str]
                    if not isinstance(output_data, dict):
                        output_row_index += 1
                        continue
                    frontend_name = output_data.get('name', '')
                    
                    if frontend_name:
                        # Replace the output name in the first column
                        # Format: | `OldName` | DataType | Description |
                        old_match = re.match(r'(\|\s*)`([^`]+)`(\s*\|)', line)
                        if old_match:
                            old_name = old_match.group(2)
                            lines[i] = re.sub(
                                r'(\|\s*)`[^`]+`(\s*\|)',
                                f'\\1`{frontend_name}`\\2',
                                line,
                                count=1
                            )
                            changes_made.append(f"[Output] {old_name} → {frontend_name}")
                
                output_row_index += 1
        
        content = '\n'.join(lines)
    
    # Save if changes were made (never write in dry-run mode)
    if content != original_content:
        if not dry_run:
            with open(doc_file, 'w', encoding='utf-8') as f:
                f.write(content)
        return True, changes_made
    
    return False, []

def validate_param_names(content, node_name, lang, frontend_translations):
    """Check the Inputs column against the frontend table, independently of renames.

    ``update_doc_with_translations`` only reports a row it can rewrite, i.e. one
    that still shows the raw schema key. A row showing a stale display name
    (``Puissance`` where the frontend now says ``Intensité``) is invisible to
    that path, so validate the rendered names directly.

    Returns (errors, warnings):
      errors   a row shows a raw schema key that the frontend translates
      warnings a row shows a name the frontend table does not know - allowed
               (some pages carry hand-localized names for keys the frontend has
               no entry for, e.g. ``model_file``), reported for visibility
    """
    node_trans = (frontend_translations.get(lang) or {}).get(node_name) or {}
    inputs = node_trans.get('inputs') or {}
    translated = {k: v['name'] for k, v in inputs.items()
                  if isinstance(v, dict) and v.get('name') and v['name'] != k}
    if not translated:
        return [], []
    known = set(translated.values()) | {k for k in inputs if k not in translated}

    errors, warnings = [], []
    in_inputs = False
    rows = []
    for line in content.split('\n'):
        if INPUTS_SECTION_RE.match(line):
            in_inputs = True
            continue
        if H2_ONLY_RE.match(line):
            in_inputs = False
            continue
        if not (in_inputs and line.strip().startswith('|')):
            continue
        cells = [c.strip() for c in line.split('|')[1:-1]]
        if not cells:
            continue
        if all(c and re.fullmatch(r':?-{2,}:?', c) for c in cells):
            # separator row: the row above it is the table header, drop it
            if rows:
                rows.pop()
            continue
        rows.append(cells)

    for cells in rows:
        first = cells[0]
        if not first:
            continue
        # Names are backticked in our pages, but a plain first cell still has to be
        # checked: otherwise a page that lost the backticks also skips this gate.
        name = first.strip('`') if re.fullmatch(r'`[^`]+`', first) else first
        # DynamicCombo rows use dotted names (model.aspect_ratio) while the
        # frontend table keys the sub-input as model_aspect_ratio, so try the
        # underscore variants too: otherwise a dotted raw key only warns.
        lookup = name
        if name not in translated and '.' in name:
            head, _, tail = name.partition('.')
            # Only a real sub-input of a schema input key qualifies: legacy pages
            # also carry names like 'double_layers.0.' whose dot is part of the label.
            # Test the raw inputs keys, not `known`: a parent whose own name the
            # frontend translates (model -> modelo) is absent from `known`, so a
            # `model.aspect_ratio` row would otherwise slip through as a warning.
            if tail and head in inputs:
                for variant in (name.replace('.', '_'), f'{head}_{tail.replace(".", "_")}'):
                    if variant in translated:
                        lookup = variant
                        break
        if lookup in translated and translated[lookup] != name:
            errors.append(f"{name} should display as {translated[lookup]}")
        elif name not in known and not any(name == n for n in translated.values()):
            warnings.append(f"'{name}' is not a current frontend name")
    return errors, warnings


def _changed_doc_pairs(base):
    """{(node_name, lang)} for docs changed against *base* (three-dot diff).

    A git failure is fatal: silently returning an empty set would make the CI
    gate pass without checking anything.
    """
    import subprocess
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", f"{base}...HEAD", "--",
             "comfyui_embedded_docs/docs/"],
            capture_output=True, text=True,
            cwd=str(DOCS_ROOT.parents[1]),   # repo root: the pathspec is root-relative
        )
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"❌ git diff against {base} could not run: {exc}", file=sys.stderr)
        sys.exit(2)
    if result.returncode != 0:
        print(f"❌ git diff against {base} failed (exit {result.returncode}): "
              f"{result.stderr.strip()}", file=sys.stderr)
        sys.exit(2)
    out = result.stdout
    pairs = set()
    for line in out.splitlines():
        parts = line.strip().split("/")
        if len(parts) >= 2 and parts[-1].endswith(".md"):
            pairs.add((parts[-2], parts[-1][:-3]))
    return pairs


def main():
    """Main function"""

    parser = argparse.ArgumentParser(
        description="Update parameter names in docs to match frontend translations"
    )
    parser.add_argument("--lang", default=None,
                        help=f"Target language (default: all of {' '.join(SUPPORTED_LANGS)})")
    parser.add_argument("--node", default=None, help="Process a single node directory")
    parser.add_argument("--dry-run", action="store_true",
                        help="Preview changes without writing files")
    parser.add_argument("--refresh", action="store_true",
                        help="Force re-fetch of frontend translations from GitHub")
    parser.add_argument("--changed-only", action="store_true",
                        help="only files changed against --base (CI gate on a PR)")
    parser.add_argument("--base", default="origin/main",
                        help="base ref for --changed-only (default: origin/main)")
    parser.add_argument("--check-only", action="store_true",
                        help="never write; exit 1 when any Inputs or Outputs name "
                             "diverges from the frontend table")
    args = parser.parse_args()

    if args.lang and args.lang not in SUPPORTED_LANGS:
        print(f"❌ Error: unknown language '{args.lang}'")
        print(f"   Supported: {', '.join(SUPPORTED_LANGS)}")
        sys.exit(1)

    target_lang = args.lang
    target_node = args.node
    dry_run = args.dry_run or args.check_only
    force_refresh = args.refresh
    
    print("=" * 80)
    print("Parameter Translation Updater")
    print("=" * 80)
    print(f"Docs root: {DOCS_ROOT}")
    print(f"Translations file: {TRANSLATIONS_FILE}")
    print(f"Target language: {target_lang or 'ALL'}")
    print(f"Target node: {target_node or 'ALL'}")
    print(f"Mode: {'Dry run (preview only)' if dry_run else 'Update files'}")
    print("=" * 80)
    print()
    
    # Load frontend translations (dry-run must not write the cache file)
    print("📖 Loading frontend translations...")
    frontend_trans = load_frontend_translations(force_refresh=force_refresh, persist=not dry_run)
    print(f"   Loaded translations for {len(SUPPORTED_LANGS)} languages\n")
    
    # Get list of nodes to process
    if target_node:
        # Constrain --node to DOCS_ROOT: absolute values or ../ traversal
        # must not make the updater write outside the docs tree. The target
        # must also be an actual node directory (not a file, not DOCS_ROOT
        # itself), otherwise the run would silently process nothing.
        candidate = (DOCS_ROOT / target_node).resolve()
        if (
            not candidate.is_relative_to(DOCS_ROOT)
            or candidate == DOCS_ROOT
            or not candidate.is_dir()
        ):
            print(f"❌ Error: --node must be a node directory inside {DOCS_ROOT}, got: {target_node}")
            sys.exit(1)
        node_dirs = [candidate]
    elif args.changed_only:
        changed = _changed_doc_pairs(args.base)
        node_dirs = []
        for node_name, _lang in changed:
            d = DOCS_ROOT / node_name
            if d.is_dir() and d not in node_dirs:
                node_dirs.append(d)
        print(f"🔎 --changed-only: {len(changed)} changed doc(s) in {len(node_dirs)} node(s)\n")
    else:
        node_dirs = [d for d in DOCS_ROOT.iterdir() if d.is_dir()]
    
    # Process each node
    total_updated = 0
    total_inputs_updated = 0
    total_outputs_updated = 0
    total_skipped = 0
    total_invalid = 0
    
    changed_pairs = _changed_doc_pairs(args.base) if args.changed_only else set()

    for node_dir in sorted(node_dirs):
        node_name = node_dir.name
        
        # Determine which languages to process. With --changed-only the language
        # set is the intersection with the PR's own files, so ``--lang fr`` on a
        # PR that only touched ja.md processes nothing instead of rewriting fr.md.
        if args.changed_only:
            changed_langs = {l for n, l in changed_pairs if n == node_name}
            if target_lang:
                langs_to_process = [target_lang] if target_lang in changed_langs else []
            else:
                langs_to_process = sorted(changed_langs)
        else:
            langs_to_process = [target_lang] if target_lang else SUPPORTED_LANGS
        
        for lang in langs_to_process:
            if lang == 'en':  # Skip English (it's the source)
                continue
            
            doc_file = node_dir / f"{lang}.md"
            if not doc_file.exists():
                continue
            
            content = doc_file.read_text(encoding="utf-8")
            name_errors, name_warnings = validate_param_names(
                content, node_name, lang, frontend_trans
            )
            for warning in name_warnings:
                print(f"⚠️  {node_name} ({lang}): {warning}")

            # Update document (update_doc_with_translations honors dry_run internally)
            updated, changes = update_doc_with_translations(
                doc_file, node_name, lang, frontend_trans, dry_run=dry_run
            )

            if name_errors:
                print(f"❌ {node_name} ({lang}): {'; '.join(name_errors)}")
                total_invalid += 1
            if updated:
                prefix = "🔍 Would update" if dry_run else "✅ Updated"
                print(f"{prefix} {node_name} ({lang}): {', '.join(changes)}")
                total_updated += 1
                if any(change.startswith("[Input]") for change in changes):
                    total_inputs_updated += 1
                if any(change.startswith("[Output]") for change in changes):
                    total_outputs_updated += 1
            elif not name_errors:
                total_skipped += 1
    
    print("\n" + "=" * 80)
    print("📊 Summary")
    print("=" * 80)
    if dry_run:
        print(f"🔍 Would update: {total_updated}")
    else:
        print(f"✅ Updated: {total_updated}")
    print(f"⏭️  Skipped: {total_skipped}")
    if total_inputs_updated or total_outputs_updated:
        print(f"   of which Inputs: {total_inputs_updated}, Outputs: {total_outputs_updated}")
    if total_invalid:
        print(f"❌ Invalid: {total_invalid}")
    if dry_run:
        print("\n💡 Run without --dry-run to apply changes")
    print("=" * 80)

    if args.check_only and total_invalid:
        print(f"\n❌ {total_invalid} file(s) show an Inputs name the frontend translates "
              f"differently - see the per-file lines above.")
        sys.exit(1)
    if args.check_only and (total_inputs_updated or total_outputs_updated):
        drift = []
        if total_inputs_updated:
            drift.append(f"{total_inputs_updated} with an Inputs name")
        if total_outputs_updated:
            drift.append(f"{total_outputs_updated} with an Outputs name")
        print(f"\n❌ {' and '.join(drift)} that differs from the ComfyUI frontend.\n"
              f"   Fix with: python docs-generation/scripts/update_param_translations.py"
              f"{' --changed-only --base ' + args.base if args.changed_only else ''}")
        sys.exit(1)

if __name__ == '__main__':
    main()

