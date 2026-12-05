<p align="center">
  <img
    src="https://raw.githubusercontent.com/AKASGamingYT/merkury-smart-home-assistant/main/brand/icon.png"
    alt="Merkury Smart"
    width="220"
  />
</p>

<h1 align="center">Merkury Smart for Home Assistant</h1>

<p align="center">
  <a href="https://github.com/AKASGamingYT/merkury-smart-home-assistant/releases">
    <img src="https://img.shields.io/github/v/release/AKASGamingYT/merkury-smart-home-assistant?label=release" alt="Latest release" />
  </a>
  <a href="https://github.com/AKASGamingYT/merkury-smart-home-assistant/stargazers">
    <img src="https://img.shields.io/github/stars/AKASGamingYT/merkury-smart-home-assistant?style=social" alt="GitHub stars" />
  </a>
</p>

<p align="center">
  Home Assistant custom integration for <strong><a href="https://www.merkurysmart.com/">Merkury Smart</a></strong> devices — the app-backed cloud path that works for current Merkury accounts.
</p>

<p align="center">
  Powered by the <a href="https://pepperos.io">Pepper OS</a> cloud (<code>api.pepperos.io</code>) — same backend as <strong>Geeni</strong> and other Pepper brands.
</p>

<!-- ha-marketplace:exclude-start -->
<p align="center"><strong>1. Install this repository</strong><br />
<em>Opens Marketplace on Home Assistant 2026.11+ · opens HACS on older versions</em><br />
<a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=AKASGamingYT&amp;repository=merkury-smart-home-assistant&amp;category=integration">
  <img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Install Merkury Smart from Marketplace or HACS" />
</a>
</p>

<p align="center"><strong>2. Add the integration</strong><br />
<em>Use after the repository is installed — starts the Merkury Smart login flow</em><br />
<a href="https://my.home-assistant.io/redirect/config_flow_start/?domain=merkury_smart">
  <img src="https://my.home-assistant.io/badges/config_flow_start.svg" alt="Add Merkury Smart integration in Home Assistant" />
</a>
</p>
<!-- ha-marketplace:exclude-end -->

---

## Why this exists

Merkury plugs and bulbs use Tuya chipsets, but **Merkury Smart app accounts live on Pepper OS**, not Smart Life or the Tuya IoT developer platform. The official [Tuya](https://www.home-assistant.io/integrations/tuya/) integration and [Xtend Tuya](https://github.com/azerty9971/xtend_tuya) often show **no devices** for Merkury-only users.

This integration logs in the same way the Merkury Smart Android app does — email/password to Pepper OS, AWS SigV4 signed requests over HTTP/2. No APK key extraction or Tuya developer account required.

| Approach | Merkury Smart app accounts | Notes |
| -------- | -------------------------- | ----- |
| Official Tuya + Xtend Tuya | Usually **no** | Needs Smart Life linking |
| **This integration** | **Yes** | Pepper OS; Merkury Smart + Geeni + other Pepper brands |
| Tuya CloudCutter + ESPHome | Yes | Permanent; breaks Merkury app control |

## Tested hardware

Verified against a live Merkury Smart account:

| Device | Model | Control |
| ------ | ----- | ------- |
| Smart plug | **MI-WW134-199W-B** | On/off via cloud `powerStateOn` |
| Outlet extender (4-outlet) | **MI-WW138-199W** | Per-outlet on/off (`powerStateOn` / `powerStateOn-{n}`), Restart |
| Light strip (indoor) | **MI-EW0200-999W** | On/off switch (light entity), Restart button |

Storefront SKU for the same plug family is **`MI-WW134-199W`** (1-pack; also **`MI-WW334-199W`** / **`MI-WW434-199W`** multi-packs) — see [Compatibility](#compatibility). The strip above is listed there under storefront SKU **`MI-EW020-999W`**. Other Merkury / Geeni plugs, bulbs, and strips on the same Pepper cloud should discover automatically if they appear in the Merkury Smart app. Brightness/color control is planned; on/off works today for switches and lights.

## Compatibility

Catalog scraped from the official [Merkury Smart store](https://www.merkurysmart.com/collections/all) (Shopify product SKUs = model numbers). Images are the storefront main listing photos. Device support status below is for **this** Home Assistant integration -- not Merkury app feature parity.

Anything that appears in the Merkury Smart or Geeni app under the same Pepper OS account should still show up via `GET /account/devices/`, even if the model is not listed here yet.

### Power Outlet

*On/off, Restart*

| | Product | Model(s) |
| --- | --- | --- |
| <img src="docs/products/MI-OW104-101W.jpg" width="72" alt="MI-OW104-101W" /> | [Outdoor Smart Plug](https://www.merkurysmart.com/products/outdoor-smart-plug) | **`MI-OW104-101W`** |
| <img src="docs/products/MI-WW134-199W.jpg" width="72" alt="MI-WW134-199W" /> | [Indoor Smart Plug](https://www.merkurysmart.com/products/smart-plug) | **`MI-WW134-199W`**, **`MI-WW334-199W`**, **`MI-WW434-199W`** |
| <img src="docs/products/MI-WW138-199W.jpg" width="72" alt="MI-WW138-199W" /> | [Outlet Extender (4-Outlets)](https://www.merkurysmart.com/products/outlet-extender-4-outlets) | **`MI-WW138-199W`** |

### Lighting

*On/off, Restart (brightness read; dimming planned)*

| | Product | Model(s) |
| --- | --- | --- |
| <img src="docs/products/MI-BW950-999W.jpg" width="72" alt="MI-BW950-999W" /> | [Color Smart Bulb](https://www.merkurysmart.com/products/copy-of-color-bulb-4-pack) | **`MI-BW950-999W`**, **`MI-BW250-999W`**, **`MI-BW450-999W`**, **`MI-BW650-999W`** |
| <img src="docs/products/MI-EW020-999W.jpg" width="72" alt="MI-EW020-999W" /> | [Strip Light (Indoor)](https://www.merkurysmart.com/products/light-strip) | **`MI-EW020-999W`** |
| <img src="docs/products/MIC-EW020-1999W.jpg" width="72" alt="MIC-EW020-1999W" /> | [Strip Light 5m (Indoor)](https://www.merkurysmart.com/products/strip-light-5m-indoor) | **`MIC-EW020-1999W`** |
| <img src="docs/products/MIC-EW025-1999W.jpg" width="72" alt="MIC-EW025-1999W" /> | [Strip Light 10m (Indoor)](https://www.merkurysmart.com/products/strip-light-20m-indoord) | **`MIC-EW025-1999W`** |
| <img src="docs/products/MIC-EW028-999W.jpg" width="72" alt="MIC-EW028-999W" /> | [Strip Light 20m (Indoor)](https://www.merkurysmart.com/products/strip-light-20m-indoor) | **`MIC-EW028-999W`** |

### Indoor Camera

*Discoverable if in the app; camera entities not implemented yet*

| | Product | Model(s) |
| --- | --- | --- |
| <img src="docs/products/MI-CW051-199W.jpg" width="72" alt="MI-CW051-199W" /> | [Smart Indoor Cam (Plug-in)](https://www.merkurysmart.com/products/indoor-cam-plug-in) | **`MI-CW051-199W`**, **`MI-CW251-199W`** |
| <img src="docs/products/MI-CW054-199W.jpg" width="72" alt="MI-CW054-199W" /> | [Auto-Tracking Indoor Cam (Plug-in)](https://www.merkurysmart.com/products/auto-tracking-indoor-cam-plug-in) | **`MI-CW054-199W`** |
| <img src="docs/products/MI-CW057-199W.jpg" width="72" alt="MI-CW057-199W" /> | [Indoor Cam (Plug-in)](https://www.merkurysmart.com/products/indoor-cam-plug-in-1) | **`MI-CW057-199W`** |
| <img src="docs/products/MI-CW062-101W.jpg" width="72" alt="MI-CW062-101W" /> | [Indoor Cam 1080p (Plug-in)](https://www.merkurysmart.com/products/indoor-cam-1080p-plug-in) | **`MI-CW062-101W`**, **`MI-CW262-101W`**, **`MI-CW462-101W`** |
| <img src="docs/products/MI-CW111-199.jpg" width="72" alt="MI-CW111-199" /> | [Auto-Tracking Indoor Cam (Plug-in)](https://www.merkurysmart.com/products/mi-cw111-199) | **`MI-CW111-199`** |
| <img src="docs/products/MI-CW137-199W.jpg" width="72" alt="MI-CW137-199W" /> | [Smart 2K window camera](https://www.merkurysmart.com/products/mi-cwx37-199w) | **`MI-CW137-199W`** |
| <img src="docs/products/MI-CW138-199W.jpg" width="72" alt="MI-CW138-199W" /> | [Indoor 2K Camera](https://www.merkurysmart.com/products/mi-cwx38-199w) | **`MI-CW138-199W`** |
| <img src="docs/products/MI-CW210-101.jpg" width="72" alt="MI-CW210-101" /> | [Indoor Cam 2K (Plug-in)](https://www.merkurysmart.com/products/mi-cw210-101) | **`MI-CW210-101`** |
| <img src="docs/products/MI-CW237-199W.jpg" width="72" alt="MI-CW237-199W" /> | [Smart 2K window camera (2-pack)](https://www.merkurysmart.com/products/mi-cw237-199w) | **`MI-CW237-199W`** |
| <img src="docs/products/MI-CW238-199W.jpg" width="72" alt="MI-CW238-199W" /> | [Indoor 2K Camera (2-pack)](https://www.merkurysmart.com/products/mi-cw238-199w) | **`MI-CW238-199W`** |
| <img src="docs/products/MI-CW239-199W.jpg" width="72" alt="MI-CW239-199W" /> | [2K Auto-Follow Indoor Cameras, 2 Pack](https://www.merkurysmart.com/products/mi-cw239-199w) | **`MI-CW239-199W`** |
| <img src="docs/products/MI-CW386-199W.jpg" width="72" alt="MI-CW386-199W" /> | [Mini Camera (3-Pack)](https://www.merkurysmart.com/products/mi-cw386-199w) | **`MI-CW386-199W`** |

### Outdoor Camera

*Discoverable if in the app; camera entities not implemented yet*

| | Product | Model(s) |
| --- | --- | --- |
| <img src="docs/products/MI-CW055-199W.jpg" width="72" alt="MI-CW055-199W" /> | [Smart Outdoor Cam (Plug-in)](https://www.merkurysmart.com/products/outdoor-cam) | **`MI-CW055-199W`** |
| <img src="docs/products/MI-CW059-199W.jpg" width="72" alt="MI-CW059-199W" /> | [Smart Outdoor PTZ Cam (Plug-in)](https://www.merkurysmart.com/products/outdoor-ptz-cam-plug-in) | **`MI-CW059-199W`** |
| <img src="docs/products/MI-CW063-101W.jpg" width="72" alt="MI-CW063-101W" /> | [Outdoor Cam (Plug-in)](https://www.merkurysmart.com/products/outdoor-cam-plug-in-1) | **`MI-CW063-101W`**, **`MI-CW363-101W`** |
| <img src="docs/products/MI-CW073-199W.jpg" width="72" alt="MI-CW073-199W" /> | [Wired Floodlight Camera with Spotlight](https://www.merkurysmart.com/products/wired-floodlight-camera-with-spotlight) | **`MI-CW073-199W`** |
| <img src="docs/products/MI-CW074-125W.jpg" width="72" alt="MI-CW074-125W" /> | [Smart Doorbell Camera, 1080p](https://www.merkurysmart.com/products/outdoor-cam-plug-in-copy) | **`MI-CW074-125W`** |
| <img src="docs/products/MI-CW084-199W.jpg" width="72" alt="MI-CW084-199W" /> | [Dual Lens PTZ Cam (Plug-in)](https://www.merkurysmart.com/products/cw084) | **`MI-CW084-199W`** |
| <img src="docs/products/MI-CW093-101.jpg" width="72" alt="MI-CW093-101" /> | [Merkury Smart 3MP Battery Doorbell Camera with Chime](https://www.merkurysmart.com/products/smart-doorbell-camera-1080p) | **`MI-CW093-101`** |
| <img src="docs/products/MI-CW107-199W.jpg" width="72" alt="MI-CW107-199W" /> | [Merkury Smart 2K Light Bulb Security Camera](https://www.merkurysmart.com/products/merkury-smart-2k-light-bulb-security-camera) | **`MI-CW107-199W`** |
| <img src="docs/products/MI-CW112-199.jpg" width="72" alt="MI-CW112-199" /> | [Dual Lens 1080P Outdoor PTZ Cam (Plug-in)](https://www.merkurysmart.com/products/cw112) | **`MI-CW112-199`** |
| <img src="docs/products/MI-CW113-199.jpg" width="72" alt="MI-CW113-199" /> | [Merkury Smart 2K Light Bulb Security Camera](https://www.merkurysmart.com/products/mi-cw113-199) | **`MI-CW113-199`** |
| <img src="docs/products/MI-CW120-101.jpg" width="72" alt="MI-CW120-101" /> | [Outdoor Cam (Plug-in)](https://www.merkurysmart.com/products/mi-cw120-199) | **`MI-CW120-101`** |
| <img src="docs/products/MI-CW136-199W.png" width="72" alt="MI-CW136-199W" /> | [1080p Removable Battery Camera](https://www.merkurysmart.com/products/mi-cw136-199w) | **`MI-CW136-199W`** |
| <img src="docs/products/MI-CW207-199W.jpg" width="72" alt="MI-CW207-199W" /> | [Merkury Smart 2K Light Bulb Security Camera (2-Pack)](https://www.merkurysmart.com/products/merkury-smart-2k-light-bulb-security-camera-copy) | **`MI-CW207-199W`** |
| <img src="docs/products/MI-CW355-199W.jpg" width="72" alt="MI-CW355-199W" /> | [Outdoor Camera 3-Pack - 1080P HD Security Bundle](https://www.merkurysmart.com/products/outdoor-camera-3-pack-1080p-hd-security-bundle) | **`MI-CW355-199W`** |



<!-- ha-marketplace:exclude-start -->
## Install in Home Assistant

Requires **Home Assistant 2024.1+** (brand icons need **2026.3+** — see [docs/BRANDING.md](docs/BRANDING.md)). Home Assistant **2026.11+** ships the built-in [Marketplace](https://www.home-assistant.io/integrations/marketplace/), which replaces HACS.

### Option A — Marketplace (Home Assistant 2026.11+, recommended)

This repository is not in the default catalog yet, so add it once as a custom repository, then install:

1. Open the [Marketplace repository link](https://my.home-assistant.io/redirect/marketplace_repository/?owner=AKASGamingYT&repository=merkury-smart-home-assistant&category=integration), **or** go to **Settings → Marketplace → Add from link** and enter `AKASGamingYT/merkury-smart-home-assistant`
2. Connect GitHub when prompted (required for custom repositories)
3. On the repository page, select **Install**
4. When setup opens (or later via **Settings → Devices & services → Add Integration → Merkury Smart** / the [config flow badge](https://my.home-assistant.io/redirect/config_flow_start/?domain=merkury_smart) above):
   - Sign in with your **Merkury Smart email and password** (same as the app)
   - Leave **brand** as **`geeni`** (required for Merkury Smart accounts on Pepper OS)
   - Choose **Production** for the cloud environment

A first install of this config-flow integration loads without a restart. After an **update**, restart when Home Assistant shows the repair.

### Option B — HACS (Home Assistant before 2026.11)

1. HACS → Integrations → ⋮ → **Custom repositories**
2. Add `https://github.com/AKASGamingYT/merkury-smart-home-assistant` as type **Integration**
3. Search **Merkury Smart**, install, and **restart Home Assistant**
4. Continue from step 4 under Option A

The install badge at the top of this README opens HACS on older Home Assistant, and the Marketplace on 2026.11+.

### Option C — Manual copy

1. **Download** the [latest release](https://github.com/AKASGamingYT/merkury-smart-home-assistant/releases/latest) or clone this repository:
   ```bash
   git clone https://github.com/AKASGamingYT/merkury-smart-home-assistant.git
   ```
2. Copy the integration folder into your Home Assistant config:
   ```text
   config/custom_components/merkury_smart/
   ```
   Include `__init__.py`, `manifest.json`, `brand/`, `pepper_cloud/`, and the rest of the package.
3. **Restart Home Assistant**, then add the integration as in Option A step 4.

Home Assistant installs `httpx[http2]` automatically from `manifest.json` on first load.

Versions come from [GitHub Releases](https://github.com/AKASGamingYT/merkury-smart-home-assistant/releases). The release tag (e.g. `v0.4.6`) matches `version` in `custom_components/merkury_smart/manifest.json` (without the `v` prefix).

**Icons:** After install, icons come from `custom_components/merkury_smart/brand/`. See [docs/BRANDING.md](docs/BRANDING.md) if a store/list view still shows a placeholder.
<!-- ha-marketplace:exclude-end -->

## After setup

- Devices from your Merkury Smart account appear as **switch** (plugs) or **light** entities, plus a **Restart** button per device (cloud command; see [docs/PEPPER_CLOUD_API.md](docs/PEPPER_CLOUD_API.md)).
- Use **Configure → Re-sync devices** on the integration card to refresh the device list.
- Poll interval defaults to cloud polling (about 30s). Fast plug reboots often finish before the next poll, so the Restart button may not show a brief `unavailable` state in Home Assistant.

## Command-line test (optional)

Validate login and device discovery before touching Home Assistant:

```powershell
python -m pip install "httpx[http2]"
python tools/test_pepper_cloud.py --email you@example.com --password "your-password"
```

Add `--diagnose` to print signed-request probes to stderr.

## Technical notes

- **Cloud:** Pepper OS `api.pepperos.io` (production)
- **Auth:** `POST /authentication/byEmail` → JWT `peppertoken` + temporary AWS credentials
- **Transport:** HTTP/2 required for signed routes (large auth headers); uses `httpx`
- **Control:** `PUT /account/devices/{id}/settings/powerStateOn/` with `{"valueJson":"1"|"0"}`; optional `PUT .../command/Restart/` (Restart button)

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/PEPPER_CLOUD_API.md](docs/PEPPER_CLOUD_API.md).

## Releases and versioning

| What | Where |
| ---- | ----- |
| Human-facing version | [GitHub Releases](https://github.com/AKASGamingYT/merkury-smart-home-assistant/releases) (`v0.4.6`, …) |
| Home Assistant / Marketplace / HACS | `custom_components/merkury_smart/manifest.json` → `"version": "0.4.6"` (no `v`) |
| Updates card in HA | Shown when Marketplace or HACS finds a newer **release** |

New versions are published as **GitHub Releases** (not tags alone). Pushing a tag matching `manifest.json` triggers the [release workflow](.github/workflows/release.yml), which publishes the matching section from [CHANGELOG.md](CHANGELOG.md) as the release notes.

**Releasing a new version:** update `CHANGELOG.md` (move notes from `[Unreleased]` into `## [x.y.z] - date`), bump `manifest.json`, commit, then `git tag vX.Y.Z` and `git push origin main --tags`.

## Project status

| Phase | Goal | Status |
| ----- | ---- | ------ |
| 0 | Architecture & docs | Done |
| 1 | Pepper OS login + discovery | Done |
| 2 | Cloud switch/light entities | Done |
| 3 | Brightness/color via settings API | Planned |
| 4 | Local LAN fallback | Research |

## Credits and acknowledgements

This integration was reverse-engineered from the **Merkury Smart** Android app (`com.merkury.geeni`) and the public **Pepper OS** API. Thanks to the projects and communities that made that possible:

| Project | Role |
| ------- | ---- |
| [PCAPdroid](https://github.com/emanuele-f/PCAPdroid) | On-device traffic capture; TLS export for API discovery |
| [apk-mitm](https://github.com/shroudedcode/apk-mitm) | Patching the Merkury Smart APK for HTTPS inspection |
| [mitmproxy](https://mitmproxy.org/) | Decrypting and documenting `api.pepperos.io` requests |
| Android **logcat** | Login flow ordering (`byToken` before signed routes) |
| Decompiled **Pepper SDK** (Merkury Smart APK) | Endpoint paths, models, and SigV4 signing behavior |
| [httpx](https://www.python-httpx.org/) / [h2](https://github.com/python-hyper/h2) | HTTP/2 client used by the integration |
| [Home Assistant](https://www.home-assistant.io/) | Platform and [custom integration](https://developers.home-assistant.io/docs/creating_integration_file_structure/) APIs |
| [HACS](https://hacs.xyz/) | Legacy distribution (pre-2026.11) and the shared default catalog |

Related integrations that informed the approach: [eufy_security](https://github.com/fuatakgun/eufy_security) (app-style cloud mimic) and community Tuya/Pepper research threads.

## License

MIT — see [LICENSE](LICENSE).
