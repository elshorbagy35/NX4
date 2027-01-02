# TUCSON Store

Signed catalog for TUCSON Store (Hyundai Tucson Gen5W).

- `catalog.json` + `catalog.json.sig`: RSA-signed catalog, published in the
  same commit. The Store app pins the public key and verifies the signature
  plus per-package SHA-256 before install. If the catalog shows INVALID
  right after a publish, wait ~5 minutes for CDN sync and retry — do not
  republish.
- `packages/*.zip.b64`: inner NEMESIS packages, base64 (unwrapped) so they
  can be published as text. The app decodes and verifies size + SHA-256.
  Latest only: superseded package files are deleted in the same publish.
  Packages over 10 MB are USB-only and never uploaded here.
- Updates never auto-install: UPDATE waits for the driver's tap.
- Internet is automatic (YAWL USB tether, Bluetooth PAN, or connected
  Wi-Fi); there is no Wi-Fi button or prompt.
- No secrets, tokens, logs, or private keys in this repo.
- CI (`.github/workflows/validate.yml`) checks signature, SHA-256, sizes,
  latest-only file match, and the 10 MB rule on every push.
