# Shelly Gate — Home Assistant Custom Integration

A cover for a gate or garage door whose operator has **one momentary input and no
position feedback** — the classic single-button opener wired to a Shelly relay.
An optional contact that reports a closed gate, for example on the Shelly's own
input, lets it follow a remote control too.

Replaces the usual template-cover approach (helpers, a 1-second template sensor
and an automation) with a single entity. Despite the name it is not tied to
Shelly hardware: any entity that can be pulsed or pressed works as the trigger.
Everything runs locally.

## Installation

Requires Home Assistant 2025.2 or newer.
<!-- ha-marketplace:exclude-start -->
[![Open your Home Assistant instance and show this repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=bwynants&repository=hass-shelly-gate&category=integration)

### Marketplace (Home Assistant 2026.11 or newer, recommended)

1. Click the badge above, or open **Settings → Marketplace → Add from link** (top right; the Marketplace needs a GitHub account connected for custom repositories).
2. Add `https://github.com/bwynants/hass-shelly-gate` with type **Integration**.
3. Install **Shelly Gate** and restart Home Assistant.

### HACS (Home Assistant 2026.10 or older)

1. In HACS, open the overflow menu → **Custom repositories**.
2. Add `https://github.com/bwynants/hass-shelly-gate` with type **Integration**.
3. Install **Shelly Gate** and restart Home Assistant.

### Manual installation

1. Copy the `custom_components/shelly_gate/` folder into your HA `config/custom_components/` directory.
2. Restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

## Getting started

1. Settings → Devices & Services → **Add integration** → Shelly Gate.
2. Pick the **trigger** (the output on the operator's push-button input) and, if you have them, the **wall button** input and the **closed sensor**.
3. Open the entry's options and enter the measured **opening and closing times**.
4. If the cover ever shows the opposite of the gate, press its **flip button**.

## Documentation

| Page | What it covers |
|---|---|
| [How it works](docs/how-it-works.md) | The press cycle, dead reckoning, the wall button, the closed sensor, restarts |
| [Configuration](docs/configuration.md) | Every set-up field and timing option, with an example |
| [Entities](docs/entities.md) | The cover, its attributes and the flip button |
| [Troubleshooting](docs/troubleshooting.md) | Drift, a reversed model, ignored presses, known limits |
| [Development](docs/development.md) | Layout and the checks on GitHub |

## License

[MIT](LICENSE).
