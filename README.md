# NX4 Cloud Store

Signed catalog for NX4 Store (Hyundai Tucson Gen5W).

- `catalog.json` + `catalog.json.sig`: RSA-signed catalog. The Store app
  pins the public key and verifies the signature plus per-package SHA-256
  before install.
- `packages/*.zip.b64`: inner NEMESIS packages, base64-encoded so they can
  be published as text. The app decodes and verifies size + SHA-256.
- No secrets, tokens, logs, or private keys in this repo.
- The Store uses any available internet automatically (Bluetooth PAN or
  connected Wi-Fi); there is no Wi-Fi button or prompt.
