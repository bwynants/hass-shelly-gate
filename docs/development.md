# Development

## In short

- **The integration is a single cover and a button**, configured through a config flow; there is no external library.
- **Every push is checked on GitHub** by Home Assistant's hassfest and the HACS validation.

## Layout

| File | What it does |
| --- | --- |
| `cover.py` | The cover: the press model, dead reckoning, the wall button, restore after restart |
| `button.py` | The flip button |
| `config_flow.py` | Set-up, reconfigure and the timings options |
| `const.py` | Keys, defaults and the press limits |
| `strings.json`, `translations/` | UI text in English and Dutch |

## Checks on GitHub

`.github/workflows/validate.yml` runs on every push to `main`, on pull requests,
daily, and by hand:

| Job | What it checks |
| --- | --- |
| Hassfest | Home Assistant's validator for the manifest and translations |
| HACS validation | The repository layout that HACS and the Marketplace expect |
