# Demo notebook artifact expectations

Status: draft coordination contract. Applies only to the demo notebook and its
demo-specific images and graphics.

## Approved language set

The approved set is an explicit allow-list, not the complete NoteCraft UI
language set. Add a language here only after approval; packaging must not infer
the demo set from `shared/i18n/`.

Current approved folders:

```text
00-start  10-en  11-es  12-fr  13-de  14-hi  15-ru  16-zh  17-ja
18-ko     19-tr   20-ar  21-fa  22-ur  23-he  24-pl  25-pt  26-uk
```

Hungarian folder `27-hu` is the next approved addition. Once it is present, the
approved list contains 19 language folders. The source of truth for future
changes is this explicit list plus the generated manifest; do not add folders
automatically when a new UI translation becomes available.

## Required format matrix

Every approved language folder must exist in both formats:

| Dimension | Current | After Hungarian | Rule |
|---|---:|---:|---|
| Language folders | 18 | 19 | Explicit approved list |
| HTML variants | 18 | 19 | One per approved language |
| CMGFM variants | 18 | 19 | One per approved language |
| Language × format | 36 | 38 | HTML and CMGFM together |
| Combined `all` package | 1 | 1 | Contains both formats; not a language |

HTML and CMGFM must remain identical in structure, pages, metadata, links,
language folders, media, and demonstrated features. Their only intended
difference is the page-file format and its required format declaration.

## Generated release outputs

Generate these outputs together from the same approved snapshot:

- one HTML ZIP;
- one CMGFM ZIP;
- one combined `all` ZIP containing both HTML and CMGFM;
- one machine-readable manifest;
- one `SHA256SUMS` file covering the generated ZIPs and manifest.

Do not create one ZIP per language unless the owner approves a contract change.
The manifest must list every approved language folder, report the HTML and CMGFM
file counts, and record the parity result. It must also bind the artifacts to
the exact source commit and version.

## Future-proof generation rules

The generator should derive expected totals from the manifest's explicit
approved-language list rather than hard-coded totals:

```text
expected_format_variants = approved_languages × 2
expected_html_count      = approved_languages
expected_cmgfm_count     = approved_languages
expected_all_packages    = 1
```

Adding a language is a controlled two-format change: add its folder to this
allow-list, generate HTML and CMGFM together, update the manifest and
checksums, and run structural and semantic parity checks. Removing or renaming
a language requires the same explicit approval. No unrelated UI languages or
core resources may enter the demo package as a side effect.

## Certification checklist

Before a draft is handed to consumers, report to SU1:

1. the final approved language-folder list and count;
2. HTML and CMGFM file counts and the expected `count × 2` matrix total;
3. the structural/semantic parity result;
4. the exact source commit;
5. the generated artifact names and SHA-256 checksums;
6. the manifest path and version.

