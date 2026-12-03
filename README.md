<p align="center">
  <img src="https://raw.githubusercontent.com/k3mpaxl/pekaway-ha-onewire-sysbus/main/custom_components/onewire_sysbus/brand/icon@2x.png" width="120" alt="1-Wire SysBus">
</p>

# 1-Wire SysBus for Home Assistant

**DS18B20 temperature sensors straight from your Raspberry Pi's 1-Wire bus.**

Reads the sensors through the Linux sysfs interface (`/sys/bus/w1/devices`) – no OWServer, no extra hardware. Sensors on the bus are found and added automatically. One of the [Pekaway VAN PI CORE](https://github.com/k3mpaxl/pekaway-vanpi-homeassistant) integrations.

[![Add to HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=k3mpaxl&repository=pekaway-ha-onewire-sysbus&category=integration)

[![Release](https://img.shields.io/github/v/release/k3mpaxl/pekaway-ha-onewire-sysbus)](https://github.com/k3mpaxl/pekaway-ha-onewire-sysbus/releases)
[![Validate](https://github.com/k3mpaxl/pekaway-ha-onewire-sysbus/actions/workflows/validate.yml/badge.svg)](https://github.com/k3mpaxl/pekaway-ha-onewire-sysbus/actions/workflows/validate.yml)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-%E2%89%A52024.12-blue)](https://www.home-assistant.io/)

## Features

- **Automatic discovery** of every sensor on the bus
- **DS18B20** (`28-*`) and the compatible families DS18S20, DS1822, DS1825 and DS28EA00
- **One temperature sensor per device**, ready for dashboards, history and automations
- **Configurable mount directory** (default `/sys/bus/w1/devices/`)
- Set up completely in the UI, no YAML

## Why you need it

| ❌ Without | ✅ With |
| :--- | :--- |
| The built-in 1-Wire integration needs an OWServer (host and port) | The Pi's own bus is read directly, nothing else to run |
| Sensors have to be wired into config files | Plug them in, they show up |

## Supported hardware

| Hardware | Notes |
| :--- | :--- |
| Raspberry Pi with the 1-Wire overlay | `dtoverlay=w1-gpio` in `config.txt` |
| DS18B20 and compatible temperature sensors | families `10`, `22`, `28`, `3B`, `42` |

Needs Home Assistant 2024.12 or newer. On the Pekaway VAN PI CORE board do **not** enable `dtoverlay=uart3` – the 1-Wire sensor uses that pin. The [VAN PI CORE setup guide](https://github.com/k3mpaxl/pekaway-vanpi-homeassistant#2-configtxt-anpassen) has the complete `config.txt`.

## Quick start

1. Click **Add to HACS** above (or HACS → ⋮ → *Custom repositories* → `https://github.com/k3mpaxl/pekaway-ha-onewire-sysbus`, category *Integration*), download, restart Home Assistant.
2. **Settings → Devices & Services → Add integration → 1-Wire SysBus**.
3. Keep the mount directory (`/sys/bus/w1/devices/`). The detected sensors are added automatically.

## Good to know

- This integration uses the domain `onewire_sysbus`, the same as [thecode/ha-onewire-sysbus](https://github.com/thecode/ha-onewire-sysbus). **Install only one of the two.**
- If no sensor is found, check that `dtoverlay=w1-gpio` is in `config.txt` and that the mount directory is right (see the Home Assistant log).

## Removal

1. **Settings → Devices & Services** → open the integration → **Delete**.
2. Optionally uninstall it in HACS.

## Credits

Based on [thecode/ha-onewire-sysbus](https://github.com/thecode/ha-onewire-sysbus), which in turn is derived from the 1-Wire integration of Home Assistant Core.

## License

MIT for this repository's own code – see [LICENSE](./LICENSE). Parts of the code come from Apache-2.0 licensed projects; their notices and the license text are in [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).
