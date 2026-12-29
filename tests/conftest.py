"""Shared fixtures: a gate made of plain states, with the pulses counted."""

from __future__ import annotations

import asyncio
from datetime import timedelta
from types import SimpleNamespace

import pytest
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import (
    MockConfigEntry,
    async_fire_time_changed,
    async_mock_service,
)

from custom_components.shelly_gate import cover as cover_module
from custom_components.shelly_gate.const import DOMAIN

TRIGGER = "switch.gate"
BUTTON = "binary_sensor.button"
SENSOR = "binary_sensor.closed"
COVER = "cover.gate"


@pytest.fixture(autouse=True)
def _custom_integrations(enable_custom_integrations):
    """Let Home Assistant load this repository's integration."""


class Gate:
    """Drives one configured gate and looks at the result."""

    def __init__(self, hass: HomeAssistant, freezer) -> None:
        self.hass = hass
        self.freezer = freezer
        self.presses = async_mock_service(hass, "switch", "turn_on")
        async_mock_service(hass, "switch", "turn_off")
        self.on_sleep = None

    async def setup(self, sensor: str | None = "on", **data) -> None:
        """Set up a gate that takes 20 s each way; sensor=None leaves it out."""
        self.hass.states.async_set(TRIGGER, "off")
        self.hass.states.async_set(BUTTON, "off")
        if sensor is not None:
            self.hass.states.async_set(SENSOR, sensor)
            data = {
                "closed_sensor_entity": SENSOR,
                "closed_sensor_state": "on",
                **data,
            }
        entry = MockConfigEntry(
            domain=DOMAIN,
            title="Gate",
            data={
                "name": "Gate",
                "trigger_entity": TRIGGER,
                "button_entity": BUTTON,
                "device_class": "gate",
                **data,
            },
            options={"travel_up_seconds": 20.0, "travel_down_seconds": 20.0},
        )
        entry.add_to_hass(self.hass)
        assert await self.hass.config_entries.async_setup(entry.entry_id)
        await self.hass.async_block_till_done()

    async def set(self, entity: str, state: str) -> None:
        self.hass.states.async_set(entity, state)
        await self.hass.async_block_till_done()

    async def wait(self, seconds: int) -> None:
        for _ in range(seconds):
            self.freezer.tick(timedelta(seconds=1))
            async_fire_time_changed(self.hass)
            await self.hass.async_block_till_done()

    async def call(self, service: str, **data) -> None:
        await self.hass.services.async_call(
            "cover", service, {"entity_id": COVER, **data}, blocking=True
        )
        await self.hass.async_block_till_done()

    async def flip(self) -> None:
        await self.hass.services.async_call(
            "button", "press", {"entity_id": "button.gate_flip_state"}, blocking=True
        )
        await self.hass.async_block_till_done()

    @property
    def state(self) -> str:
        return self.hass.states.get(COVER).state

    @property
    def position(self) -> int:
        return self.hass.states.get(COVER).attributes["current_position"]


@pytest.fixture
def gate(hass: HomeAssistant, freezer, monkeypatch) -> Gate:
    """A gate whose pulses and gaps pass on the frozen clock."""
    result = Gate(hass, freezer)

    async def sleep(seconds: float) -> None:
        freezer.tick(timedelta(seconds=seconds))
        if result.on_sleep:
            result.on_sleep()
        await asyncio.sleep(0)

    monkeypatch.setattr(
        cover_module, "asyncio", SimpleNamespace(Lock=asyncio.Lock, sleep=sleep)
    )
    return result
