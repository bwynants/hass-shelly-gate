# Configuration

## In short

- **Add a gate** under Settings → Devices & Services → **Add integration** → Shelly Gate. You pick a name, the trigger, an optional wall button and the type.
- **Then set the timings** in the entry's options: opening time, closing time, pulse length and the gap between pulses.
- **Change the entities later** with **Reconfigure** on the entry. The timings stay as they are.
- **One trigger, one gate**: a trigger already used by another gate is refused.

## Adding a gate

Settings → Devices & Services → **Add integration** → Shelly Gate.

| Field | What it is |
| --- | --- |
| Name | The name of the cover entity, for example *Garage Tuin*. |
| Trigger | The output wired to the operator's push-button input. A `switch` or `input_boolean` is pulsed on and then off; a `button`, `input_button`, `script` or `scene` is fired once. |
| Wall button | Optional. A `binary_sensor`, `input_boolean` or `switch` that reports a press on the physical button. It cannot be the same entity as the trigger. See [why the wall button matters](how-it-works.md#why-the-wall-button-matters). |
| Type | Device class: garage door, gate, door, shutter, awning or curtain. It sets the icon and the wording. |

## Timings

Open the entry's options and enter what you measured. The position is worked out
from these values, so they are what makes it accurate.

| Option | Default | Range | What it is |
| --- | --- | --- | --- |
| Opening time | 30 s | 1–600 s | How long the gate takes from fully closed to fully open. |
| Closing time | 30 s | 1–600 s | How long the gate takes from fully open to fully closed. |
| Pulse length | 0.4 s | 0.1–5 s | How long the trigger is held on to count as one press. Ignored for a button, script or scene trigger. |
| Gap between pulses | 1 s | 0.2–10 s | How long to wait between presses when several are needed. Too short and the operator ignores them. |

## Example

A garden gate on a Shelly with a detached input:

- Trigger: `switch.garage_tuin_control`
- Wall button: `binary_sensor.garage_tuin_button`
- Opening and closing time: whatever the gate actually takes

