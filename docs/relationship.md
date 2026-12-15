# How notecraft-assets relates to notecraft

This repository holds shared content. It doesn't build anything on its own. The NoteCraft desktop app (`AlienTechSoftware/notecraft`) reads it at a commit it pins.

## Who owns what

| Thing | Owner | Where |
|---|---|---|
| Fonts, translations, icons, brand, dictionaries, OCR models, stickers, app icon, demo images | notecraft-assets | `shared/` |
| Welcome and demo notebook source | notecraft-assets | `shared/welcome-notebook/`, `shared/demo-notebook/` |
| Third-party test corpus, with licences (large samples in Git LFS) | notecraft-assets | `shared/fixtures/import/3p/` |
| Which assets commit a notecraft build uses | notecraft | `assets.lock` in notecraft |
| Code, version, releases | notecraft | `notecraft` |

## The link is one commit

notecraft's `assets.lock` names one commit of this repository. A notecraft build checks out that commit into `.notecraft-assets/` and compiles from it. Changes to `main` here reach notecraft only when a notecraft PR moves the pin.

```mermaid
flowchart LR
  subgraph NA["notecraft-assets (this repo)"]
    MAIN["main"]
    PINNED["the commit notecraft pins"]
  end
  subgraph NC["notecraft"]
    LOCK["assets.lock"]
    BUILD["build, tests and release"]
  end
  MAIN -. "a PR here merges to main" .-> MAIN
  LOCK -- "names one commit" --> PINNED
  PINNED --> BUILD
  MAIN -. "not read by builds or releases" .-> BUILD
```

## Changing a shared file

Changes here go through a PR and merge to `main`. The notecraft change that uses them comes after.

```mermaid
sequenceDiagram
  autonumber
  actor Dev
  participant NA as notecraft-assets
  participant NC as notecraft
  Dev->>NA: PR adds or changes a file under shared/
  NA->>NA: review, merge to main (commit A)
  Dev->>NC: PR uses the file and sets assets.lock to A
  NC->>NC: CI checks out A and runs the gates
  NC->>NC: merge through the merge queue
```

Rules:
- Merge the change here first. A notecraft PR must not point at a commit that isn't on `main`.
- Every file under `shared/` needs a row in `ATTRIBUTION.md`, with its origin and licence.
- Adding a file here changes nothing in notecraft until a notecraft PR uses it and moves the pin.

## Planned

- A daily check in notecraft that runs its gates against the latest `main` here, then opens a PR to move `assets.lock` if they pass, or an issue if they fail. Until that exists, the pin only moves by hand.
- The Welcome and demo notebooks are generated from `shared/demo-notebook/` at build time, with the version passed in. Nothing generated is committed back here.

The notecraft-side description, with the release sequence, is `docs/assets.md` in `AlienTechSoftware/notecraft`.
