# NX4 Cloud Store

Signed catalog for NX4 Store (Hyundai Tucson Gen5W). Own packages only;
creator packages are not redistributed here.

- `catalog.json` + `catalog.json.sig`: RSA-signed catalog. The Store app
  pins the public key and verifies the signature plus per-package SHA-256
  before install.
- `packages/*.zip.b64`: inner NEMESIS packages, base64-encoded so they can
  be published as text. The app decodes and verifies size + SHA-256.
- No secrets, tokens, logs, or private keys in this repo.
- Wi-Fi in the Store starts OFF so CarPlay can work; tap ON to check.
