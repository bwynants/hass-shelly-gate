# Entities

## In short

- **Each gate gets two entities**: the cover and a flip button.
- **The cover** opens, closes, stops and moves to a position, and shows what the next press would do.
- **The flip button** turns the model upside down without pulsing the operator.

## Cover

`cover.<name>`, with the device class chosen at set-up.

| Supports | |
| --- | --- |
| Open, close, stop | Translated into the presses the operator needs; see [the press cycle](how-it-works.md#the-press-cycle). |
| Set position | Moves to a position from 0 to 100, dead-reckoned from the travel times. |

| Attribute | What it shows |
| --- | --- |
| `next_press` | What one press would do now: `open`, `close` or `stop`. |
| `trigger_entity` | The entity that is pulsed or pressed. |
| `closed_sensor_entity` | The closed sensor. Only present when one is configured. |

## Flip button

`button.<name>_flip_state`. Pressing it turns the model upside down **without
pulsing the operator**: closed becomes open, 30 % becomes 70 %, opening becomes
closing. Use it when the gate was moved behind Home Assistant's back and the cover
shows the opposite of what you see. With a [closed sensor](how-it-works.md#the-closed-sensor)
it does nothing while the gate is closed, and never turns an open gate into a closed one. See [troubleshooting](troubleshooting.md).
