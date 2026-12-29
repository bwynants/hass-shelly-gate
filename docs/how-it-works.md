# How it works

## In short

- **The operator has one input and cycles through its own states**: every press opens, stops, closes or stops it, depending on where it is.
- **Shelly Gate keeps a model of that cycle** and turns `open`, `close` and `set_position` into the number of presses the operator needs.
- **The position is worked out from the travel times**, not measured. It is republished every second while the gate moves.
- **A wall-button press only moves the model.** The operator already reacted to it, so Shelly Gate sends no pulse of its own.
- **An optional closed sensor overrules the model**, so a gate moved by a remote control is noticed.
- **After a restart** the position and the last direction come back, and a movement that was running is assumed to have finished.

## The press cycle

Every press advances the operator through its own cycle:

| Operator is | A press makes it |
| --- | --- |
| closed | open |
| open | close |
| moving | stop |
| stopped half way | move the *opposite* way to last time |

`open`, `close` and `set_position` are translated into however many presses that
cycle needs. Reopening a gate that was stopped on its way up costs three presses,
because the operator insists on going down, stopping, and only then going back up.
Between presses Shelly Gate waits for the *gap between pulses* set in the
[options](configuration.md#timings).

The cover's `next_press` attribute shows what the next press would do: `open`,
`close` or `stop`.

## Position

The position is dead-reckoned from the configured opening and closing times and
republished every second while the gate moves. It is only as accurate as those
times, so measure them with a stopwatch. A position within 0.5 % of an end stop
counts as fully open or fully closed.

## Why the wall button matters

A template cover typically answers a wall-button press with `cover.toggle`. That
pulses the relay a second time and undoes the press.

Here a wall-button press only advances the model. The operator has already acted on
it, so no pulse is sent. A press is counted when the wall-button entity turns `on`
from any other state.

## The closed sensor

A contact that reports a fully closed gate is optional. Without one, everything works
from the travel times alone. With one, the sensor has the last word:

| What happens | What the cover does |
| --- | --- |
| The sensor releases without a press Shelly Gate knows of | Goes to `opening` and counts up to `open`. No pulse is sent. |
| The sensor reports closed | Goes to `closed` at 0 %, whatever the model thought. |
| The closing time is up but the sensor does not report closed | Stays `closing` at 1 % for another 10 seconds, then becomes `open` with a warning in the log. It does not press again: something may be in the way. |
| The gate is told to open but the sensor still reports closed after 10 seconds | Goes back to `closed` with a warning in the log. |
| `close` is called while the gate is closed | Nothing is pulsed. |
| The sensor is unavailable | Falls back to the travel times until it returns. |

The sensor only knows *closed* and *not closed*:

- A gate that something else closes stays `open` until it arrives; there is no
  `closing` on the way.
- A gate that something else stops half way is not noticed.

A release has to last half a second before it counts, so a bouncing contact does not
look like a movement.

## What survives a restart

The position and the direction of the last movement are restored. A restart *during*
travel is assumed to have completed: the operator keeps running while Home
Assistant is down.

With a closed sensor the restored state is checked against it. A gate that was closed
but no longer is, is taken to be fully open.
