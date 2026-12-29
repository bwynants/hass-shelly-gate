"""The cover, with and without a closed sensor."""

import pytest
from homeassistant.core import State
from pytest_homeassistant_custom_component.common import mock_restore_cache

from .conftest import BUTTON, COVER, SENSOR


async def open_fully(gate) -> None:
    await gate.call("open_cover")
    await gate.set(SENSOR, "off")
    await gate.wait(22)
    assert (gate.state, gate.position) == ("open", 100)
    gate.presses.clear()


# --- without a sensor nothing changes ---------------------------------------


async def test_no_sensor_cycle(gate) -> None:
    await gate.setup(sensor=None)
    assert "closed_sensor_entity" not in gate.hass.states.get(COVER).attributes
    await gate.call("open_cover")
    assert gate.state == "opening"
    await gate.wait(22)
    assert (gate.state, gate.position) == ("open", 100)
    await gate.call("close_cover")
    assert gate.state == "closing"
    await gate.wait(22)
    assert (gate.state, gate.position) == ("closed", 0)
    assert len(gate.presses) == 2


async def test_no_sensor_button_and_flip(gate) -> None:
    await gate.setup(sensor=None)
    await gate.set(BUTTON, "on")
    assert gate.state == "opening"
    await gate.wait(22)
    await gate.flip()
    assert gate.state == "closed"
    assert not gate.presses


async def test_no_sensor_reopen_takes_three_presses(gate) -> None:
    await gate.setup(sensor=None)
    await gate.call("open_cover")
    await gate.wait(8)
    await gate.call("stop_cover")
    gate.presses.clear()
    await gate.call("open_cover")
    assert gate.state == "opening"
    assert len(gate.presses) == 3


# --- moved by something else ------------------------------------------------


@pytest.mark.parametrize(("closed", "released"), [("on", "off"), ("off", "on")])
async def test_external_open_and_close(gate, closed, released) -> None:
    await gate.setup(sensor=closed, closed_sensor_state=closed)
    assert gate.state == "closed"
    await gate.set(SENSOR, released)
    await gate.wait(1)
    assert gate.state == "opening"
    await gate.wait(21)
    assert (gate.state, gate.position) == ("open", 100)
    await gate.set(SENSOR, closed)
    assert (gate.state, gate.position) == ("closed", 0)
    assert not gate.presses


async def test_external_close_while_opening(gate) -> None:
    await gate.setup()
    await gate.set(SENSOR, "off")
    await gate.wait(5)
    await gate.set(SENSOR, "on")
    assert (gate.state, gate.position) == ("closed", 0)


async def test_bounce_on_arrival(gate) -> None:
    await gate.setup()
    await gate.set(SENSOR, "off")
    await gate.set(SENSOR, "on")
    await gate.wait(2)
    assert gate.state == "closed"


# --- our own movements ------------------------------------------------------


async def test_own_open_is_not_external(gate) -> None:
    await gate.setup()
    await gate.call("open_cover")
    await gate.wait(2)
    await gate.set(SENSOR, "off")
    await gate.wait(3)
    assert gate.state == "opening"
    assert len(gate.presses) == 1


async def test_bounce_on_departure_keeps_target(gate) -> None:
    await gate.setup()
    await gate.call("set_cover_position", position=50)
    for state in ("off", "on", "off"):
        await gate.set(SENSOR, state)
    await gate.wait(15)
    assert (gate.state, gate.position) == ("open", 50)
    assert len(gate.presses) == 2


async def test_wall_button_with_sensor(gate) -> None:
    await gate.setup()
    await gate.set(BUTTON, "on")
    await gate.set(SENSOR, "off")
    await gate.wait(3)
    assert gate.state == "opening"
    assert not gate.presses


async def test_close_waits_for_sensor(gate) -> None:
    await gate.setup()
    await open_fully(gate)
    await gate.call("close_cover")
    await gate.wait(23)
    assert (gate.state, gate.position) == ("closing", 1)
    await gate.set(SENSOR, "on")
    assert (gate.state, gate.position) == ("closed", 0)
    assert len(gate.presses) == 1


async def test_close_never_confirmed(gate, caplog) -> None:
    await gate.setup()
    await open_fully(gate)
    await gate.call("close_cover")
    await gate.wait(32)
    assert (gate.state, gate.position) == ("open", 1)
    assert "should be closed by now" in caplog.text
    assert len(gate.presses) == 1
    # And it can be told to close again.
    await gate.call("close_cover")
    assert gate.state == "closing"


async def test_open_never_started(gate, caplog) -> None:
    await gate.setup()
    await gate.call("open_cover")
    await gate.wait(12)
    assert (gate.state, gate.position) == ("closed", 0)
    assert "told to open" in caplog.text
    assert len(gate.presses) == 1


async def test_close_when_closed_never_pulses(gate) -> None:
    await gate.setup()
    await gate.call("close_cover")
    assert not gate.presses


async def test_gate_closes_during_press_sequence(gate) -> None:
    """Closing an opening gate: stop, then it shuts by itself: no more presses."""
    await gate.setup()
    await gate.set(SENSOR, "off")
    await gate.wait(8)
    gate.on_sleep = lambda: gate.hass.states.async_set(SENSOR, "on")
    await gate.call("close_cover")
    assert gate.state == "closed"
    assert len(gate.presses) == 1


async def test_open_command_right_after_external_open(gate) -> None:
    """Inside the debounce the gate is known to be opening: do not stop it."""
    await gate.setup()
    await gate.set(SENSOR, "off")
    await gate.call("open_cover")
    assert gate.state == "opening"
    assert not gate.presses


# --- sensor missing, restarts, flip -----------------------------------------


async def test_unavailable_falls_back(gate) -> None:
    await gate.setup()
    await gate.set(SENSOR, "unavailable")
    assert gate.state == "closed"
    await gate.call("open_cover")
    await gate.wait(22)
    await gate.call("close_cover")
    await gate.wait(22)
    assert gate.state == "closed"
    await gate.set(SENSOR, "off")
    assert (gate.state, gate.position) == ("open", 100)
    await gate.set(SENSOR, "unavailable")
    await gate.set(SENSOR, "on")
    assert gate.state == "closed"


@pytest.mark.parametrize(
    ("stored", "stored_position", "sensor", "expected"),
    [
        ("closed", 0, "off", ("open", 100)),
        ("closing", 40, "off", ("open", 100)),
        ("open", 100, "on", ("closed", 0)),
        ("open", 40, "off", ("open", 40)),
    ],
)
async def test_restart(gate, stored, stored_position, sensor, expected) -> None:
    mock_restore_cache(
        gate.hass, [State(COVER, stored, {"current_position": stored_position})]
    )
    await gate.setup(sensor=sensor)
    assert (gate.state, gate.position) == expected


async def test_flip_respects_sensor(gate) -> None:
    await gate.setup()
    await gate.flip()
    assert gate.state == "closed"
    await open_fully(gate)
    await gate.flip()
    assert (gate.state, gate.position) == ("open", 1)
