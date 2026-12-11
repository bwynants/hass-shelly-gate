# Troubleshooting

## In short

- **The cover shows the opposite of the gate**: press the flip button.
- **The position drifts**: the gate was moved without Home Assistant knowing. It corrects itself at the next end stop.
- **The gate briefly goes the wrong way**: that is the operator's cycle, not a bug.
- **The operator ignores presses**: make the gap between pulses or the pulse length longer.

## The cover shows the opposite of the gate

Press `button.<name>_flip_state`. It turns the model upside down without pulsing the
operator: closed becomes open, 30 % becomes 70 %, opening becomes closing.

This happens when the gate was moved behind Home Assistant's back, for example by a
remote control, and the model ended on the wrong end stop.

## The position drifts

The position is dead-reckoned. It drifts when the gate is driven by a remote control
or by pressing the relay directly, and only resyncs when the gate next reaches an
end stop.

- Add the **wall button** so presses on the physical button are followed; see
  [configuration](configuration.md#adding-a-gate).
- Check the **opening and closing times** with a stopwatch. They can differ.

## The gate briefly moves the wrong way

Reversing direction from a mid-travel stop makes the gate move the wrong way for a
moment. The operator's cycle is open → stop → close → stop, and the presses cannot
be skipped. See [the press cycle](how-it-works.md#the-press-cycle).

## The operator ignores presses

- If a single press does nothing, make the **pulse length** longer.
- If the first press of a sequence works but later ones do not, make the **gap
  between pulses** longer.

Both are in the entry's [options](configuration.md#timings).

