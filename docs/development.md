# Development

## In short

- **The integration is a single cover and a button**, configured through a config flow; there is no external library.
- **The tests** run against a real Home Assistant core with `pytest`.
- **Every push is checked on GitHub** by Home Assistant's hassfest and the HACS validation.

## Layout

| File | What it does |
| --- | --- |
| `cover.py` | The cover: the press model, dead reckoning, the wall button, the closed sensor, restore after restart |
| `button.py` | The flip button |
| `config_flow.py` | Set-up, reconfigure and the timings options |
| `const.py` | Keys, defaults and the press limits |
| `strings.json`, `translations/` | UI text in English and Dutch |

## Tests

The tests need the Python version of the current Home Assistant release:

```sh
pip install -r requirements_test.txt
pytest
```

## Checks on GitHub

`.github/workflows/validate.yml` runs on every push to `main`, on pull requests,
daily, and by hand:

| Job | What it checks |
| --- | --- |
| Hassfest | Home Assistant's validator for the manifest and translations |
| Tests | `pytest` against Home Assistant |
| HACS validation | The repository layout that HACS and the Marketplace expect |
