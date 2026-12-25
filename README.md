# NX4 Cloud Store

## Description — what this is

Signed package catalog for **NX4 Store** on the Hyundai Tucson (NX4) Korean
Gen5W head unit. The Store app reads this repo over HTTPS so packages can be
installed and updated from the car, without a USB stick every time.

- **Our packages only.** Creator packages (for example Gor/xwtk NEMESIS
  packages) are **not** redistributed here — they stay on USB / the NEMESIS
  Store.
- `catalog.json` + `catalog.json.sig`: RSA-signed catalog. The Store app
  pins the public key and verifies the signature, then verifies each
  package's size + SHA-256 before install. A tampered catalog or package
  fails closed — it is not installed.
- `packages/*.zip.b64`: inner NEMESIS packages, base64-encoded so they can
  be published as text. The app decodes and verifies size + SHA-256.
- No account or token is needed to read this catalog.
- No secrets, tokens, logs, or private keys in this repo.

## Depends on NEMESIS — what it needs

- **NEMESIS 1.17.4 or 1.18** installed on the head unit. Packages here
  declare `minNemesis 1.17.4`, so they work on both.
- **Package format (descriptor) 1.2** for every package in this catalog.
  Format 1.2 installs on NEMESIS 1.17.4 and on 1.18.
- Creator packages use format **1.3** — that is normal for them, but they
  are not in this catalog; install those from USB / the NEMESIS Store.
- Head unit: **Android 4.4.2 / SDK19** (Gen5W). Packages fail closed on
  anything else.
- **Wi-Fi starts OFF** in the Store so wireless CarPlay can work. Tap the
  Wi-Fi toggle ON to check for packages, then OFF again afterwards.
- Installs happen one package at a time, on tap. There is no blind
  "update all".

## Version — installed vs available

Each package has two version numbers:

- **Version name** — the human version, for example `0.1.5`.
- **Version code (vc)** — a number that only goes up, for example `vc6`.
  The Store compares version codes to decide what to offer:

| Available vs installed | Store shows | Meaning |
|---|---|---|
| Higher vc | **UPDATE** | Newer package, install over the old one |
| Same vc | **REINSTALL** | Same package, install again over itself |
| Lower vc | **ROLLBACK** | Older package, going back on purpose |

Example: installed `V1.0.1 vc09`, available `V1.0.2 vc10` → **UPDATE**.

- Current catalog: **catalog v11**. The Store refuses an older catalog
  than the one it has already seen.
- Current Store: **NX4 Store V0.1.5 vc6** — it updates itself from its own
  catalog entry, like every other package here.
- New releases always get a new version name + higher version code, so
  they install as updates over the old version. No uninstall needed.

## Packages in this catalog (v11)

All packages: descriptor **1.2**, depends on **NEMESIS ≥ 1.17.4**
(works on 1.17.4 and 1.18), Android 4.4.2 / SDK19.

| Package | Version | Description | Depends on |
|---|---|---|---|
| NX4 Store | 0.1.5 vc6 | Cloud packages for the Tucson; public catalog, no account needed | NEMESIS ≥ 1.17.4, format 1.2 |
| N-Performance | 2.0.1 vc235 | Performance dash | NEMESIS ≥ 1.17.4, format 1.2 |
| N-TUCSON | 1.0.1 vc36 | Tucson dash | NEMESIS ≥ 1.17.4, format 1.2 |
| NX4 Cleaner | 1.0.1 vc8 | Log/cache cleaner with audit fixes | NEMESIS ≥ 1.17.4, format 1.2 |
| NX4 DATC Probe | 1.0.0 vc1 | Climate (DATC) signal probe | NEMESIS ≥ 1.17.4, format 1.2 |
| NX4-Lumen | 1.0.1 vc11 | Lumen dash; theme + trip survive NEMESIS update | NEMESIS ≥ 1.17.4, format 1.2 |
| N-Orbit | 1.0.1 vc7 | Orbit dash | NEMESIS ≥ 1.17.4, format 1.2 |
| N-Twin | 1.0.2 vc10 | Twin dash; settings backup survives update | NEMESIS ≥ 1.17.4, format 1.2 |
| NDash | 0.4.7 vc82 | NDash build with BCM 12V, (P) lamp, D-target, MyDash2, LogsV9 | NEMESIS ≥ 1.17.4, format 1.2 |

## How the Store uses this repo

1. Tap Wi-Fi ON in the Store, then check packages.
2. The Store downloads `catalog.json` + `catalog.json.sig` and verifies
   the signature against the pinned public key.
3. On install tap, it downloads the package, decodes it, and verifies
   size + SHA-256 against the signed catalog.
4. Only then is the package queued to NEMESIS for install — one at a
   time. Any failure is shown in the Store with the reason, and nothing
   unverified is installed.
5. Tap Wi-Fi OFF again so wireless CarPlay works as before.
