"""Set-up and reconfigure with the optional closed sensor."""

import pytest
from homeassistant.config_entries import SOURCE_USER
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.shelly_gate.const import DOMAIN

BASE = {"name": "Gate", "trigger_entity": "switch.gate", "device_class": "gate"}
SENSOR = {
    "closed_sensor_entity": "binary_sensor.closed",
    "closed_sensor_state": "off",
}


async def submit(hass, user_input):
    flow = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}
    )
    return await hass.config_entries.flow.async_configure(flow["flow_id"], user_input)


async def test_without_sensor(hass) -> None:
    result = await submit(hass, BASE)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == BASE


async def test_with_sensor(hass) -> None:
    result = await submit(hass, {**BASE, **SENSOR})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {**BASE, **SENSOR}


@pytest.mark.parametrize("same_as", ["switch.gate", "binary_sensor.button"])
async def test_sensor_in_two_roles(hass, same_as) -> None:
    result = await submit(
        hass,
        {
            **BASE,
            "button_entity": "binary_sensor.button",
            "closed_sensor_entity": same_as,
        },
    )
    assert result["errors"] == {"closed_sensor_entity": "sensor_same_entity"}


async def test_reconfigure_removes_sensor(hass) -> None:
    entry = MockConfigEntry(domain=DOMAIN, title="Gate", data={**BASE, **SENSOR})
    entry.add_to_hass(hass)
    flow = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(flow["flow_id"], BASE)
    assert result["reason"] == "reconfigure_successful"
    assert dict(entry.data) == BASE
    await hass.async_block_till_done()
