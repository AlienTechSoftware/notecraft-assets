<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="shared/brand/notecraft-social-dark.png">
    <img alt="NoteCraft. A clean-room OneNote recreation for local files and sync on your terms." src="shared/brand/notecraft-social-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://notecraft.cloud/"><img src="shared/brand/try-notecraft-badge.png" alt="Try NoteCraft!" height="40"></a>
  &nbsp;
  <a href="https://discord.gg/KZfCj8SDr"><img alt="Join the NoteCraft Discord" src="https://img.shields.io/badge/Discord-NoteCraft-884ACB?style=flat-square&logo=discord&logoColor=white"></a>
  &nbsp;
  <a href="https://github.com/AlienTechSoftware/notecraft"><img alt="NoteCraft desktop" src="https://img.shields.io/badge/Desktop-notecraft-884ACB?style=flat-square"></a>
</p>

<h1 align="center">NoteCraft Assets</h1>

<p align="center">
  <b>The shared artwork, translations, fonts and demo notebooks behind every NoteCraft app.</b>
</p>

<p align="center">
  Your notes are ordinary folders and files on your device. These assets are what the apps show on top of them: the koala, the interface languages, the welcome notebook, and the typefaces that keep every script readable.
</p>

---

## What is in here

| Folder | Contents | Used by |
|---|---|---|
| [`shared/i18n/`](shared/i18n) | 24 translation tables, including two pseudo-locales for testing | Every app |
| [`shared/fonts/`](shared/fonts) | 55 fonts with their licences, covering Latin, Arabic, Hebrew, Devanagari, CJK and more | Every app |
| [`shared/brand/`](shared/brand) | Logos, social cards, the Try NoteCraft! badge, and the brand guides | Docs, web, installers |
| [`shared/demo-notebook/`](shared/demo-notebook) | The demo notebook, in HTML and Markdown, in 17 languages | Packaging |
| [`shared/welcome-notebook/`](shared/welcome-notebook) | The welcome notebook a new user sees first | Every app |
| [`shared/demo-images/`](shared/demo-images) | Localized banners for the welcome pages | Welcome notebook |
| `desktop/` | Desktop-only assets (placeholder) | Desktop |
| `mobile/` | Mobile assets, shared by Android and iOS (placeholder) | Mobile |

Everything starts in `shared/`. An asset moves out only when it is proven to be used by one platform.

## The brand

NoteCraft purple is the one colour that holds the brand together.

| Colour | Hex | Used for |
|---|---|---|
| ![#884ACB](https://img.shields.io/badge/-%20-884ACB?style=flat-square) NoteCraft purple | `#884ACB` | Logo, badges, Discord `nc_admin` |
| ![#643CEA](https://img.shields.io/badge/-%20-643CEA?style=flat-square) AlienTech purple | `#643CEA` | AlienTech badge |
| ![#B794E6](https://img.shields.io/badge/-%20-B794E6?style=flat-square) Light purple | `#B794E6` | Discord `nc_dev` |

Full palette, including the website theme tokens: [`shared/brand/colors.md`](shared/brand/colors.md).

### Which logo to use

- **App icon and installers:** `shared/brand/notecraft-512.png`, scaled down as needed. Smaller sizes are 256, 128, 64 and 32 px.
- **README and web pages:** the Try NoteCraft! badge for links to the demo, and the social card for link previews. Use the dark card on dark pages and the light card on light pages.
- **The koala is NoteCraft's mark.** Do not substitute the AlienTech mascot for it.

Full guide: [`shared/brand/logos.md`](shared/brand/logos.md).

## Use these assets

Packaging pins one published version of this repository, so every build uses the same files. Each version is a tag, and a tag is never moved or reused.

```text
tag     v0.1.0   (planned: first published version)
commit  <full SHA the tag points to>
sha256  <checksum of the tag's archive>
```

Only add files here that an app or its packaging reads. Each file must have a row in [`ATTRIBUTION.md`](ATTRIBUTION.md) in the same change.

## Licences

This repository is **not** one licence. Check the file you use.

| What | Licence |
|---|---|
| Text, layout and placeholder files | MIT OR Apache-2.0 ([LICENSE-MIT](LICENSE-MIT), [LICENSE-APACHE](LICENSE-APACHE)) |
| Fonts in `shared/fonts/` | SIL Open Font License 1.1, or the licence beside each font |
| Koala artwork, logos, social cards and banners | Not MIT or Apache-2.0. See [`NOTICE`](NOTICE) and [`ATTRIBUTION.md`](ATTRIBUTION.md) |
| Sponsor button | MIT OR Apache-2.0 |

Every file has its provenance and licence status in [`ATTRIBUTION.md`](ATTRIBUTION.md). The licence summary for the whole project is in [`NOTICE`](NOTICE).

## Related repositories

- [**notecraft**](https://github.com/AlienTechSoftware/notecraft): the desktop app. It pins one commit of this repository in `assets.lock`. How the two connect is in [`docs/relationship.md`](docs/relationship.md).
- [**notecraft-android**](https://github.com/AlienTechSoftware/notecraft-android): the touch app.

---

<p align="center">
  <sub>NoteCraft is an independent, third-party open-source project. It is not affiliated with, endorsed by or sponsored by ArtCraft, <a href="https://getartcraft.com/">getartcraft.com</a> or its <a href="https://discord.com/invite/artcraft">ArtCraft Discord</a>.</sub>
</p>
