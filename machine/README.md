# Machine-readable repository navigation

[Project home](../README.md) · [Agent instructions](../AGENTS.md) · [Reader entrypoint](../llms.txt)

The indexes organize the existing repository without relocating canonical files. They are discovery aids, not independent scientific validation.

| File | Purpose |
| :--- | :--- |
| [repository-map.json](repository-map.json) | Baseline tracked-file inventory, semantic roles, byte counts and Git blob identifiers |
| [chapter-map.json](chapter-map.json) | Ordered chapters, exact headings, laboratory/test links, teaching weeks and literal citation IDs |
| [validate_index.py](validate_index.py) | Standard-library structural and path checks |

## Reading order

Start with llms.txt, AGENTS.md and the chapter map. Retrieve only the relevant chapter, code, tests, data contract and source register. Assets marked visual_on_demand are not default text-corpus inputs. Do not treat an SVG's embedded image encoding as instructional prose.

## Snapshot contract

repository-map.json contains a columns array and a files array of positional rows. Each row follows the declared column order: path, role, bytes, git_blob_sha. Paths are repository-relative and case-sensitive. Blob identities describe the recorded snapshot; index entrypoints list generated index files separately to avoid self-referential hashes. Files moved after a historical baseline retain their original blob identity. The artwork relocation register records original paths. Role labels are editorial classifications, not validation results.

chapter-map.json records exact headings and literal source-register IDs from each chapter. Empty ID arrays mean no matching ID was found, not that a chapter lacks references. Recommended prerequisites reflect sequential reading, not institutional requirements.

## Validation

From repository root:

```sh
python machine/validate_index.py
```

The validator checks path coverage, duplicate paths, index structure, chapter ordering, headings, literal reference IDs, teaching-week alignment and mapped source/test paths. Git tracked-file coverage is checked when Git is available. It does not verify every Markdown hyperlink, current blob hashes, scientific claims, PDF compilation or laboratory execution. Refresh indexes when paths or chapter headings change.
