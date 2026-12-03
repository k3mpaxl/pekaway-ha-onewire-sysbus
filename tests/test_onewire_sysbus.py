"""Tests for the 1-Wire SysBus integration: config flow and setup."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant.common import MockConfigEntry

from custom_components.onewire_sysbus.const import CONF_MOUNT_DIR, DOMAIN


class FakeSensor:
    """One DS18B20 as pi1wire would return it."""

    def __init__(self, mac_address: str, temperature: float) -> None:
        self.mac_address = mac_address
        self._temperature = temperature

    def get_temperature(self) -> float:
        return self._temperature


class FakePi1Wire:
    """Two DS18B20 sensors on the bus."""

    def __init__(self, mount_dir: str) -> None:
        self.mount_dir = mount_dir

    def find_all_sensors(self) -> list[FakeSensor]:
        return [FakeSensor("28aabbccddee", 21.46), FakeSensor("28112233445566", -3.04)]


async def test_user_flow_creates_entry(hass: HomeAssistant, tmp_path: Path) -> None:
    """An existing mount directory is accepted."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": "user"}
    )
    assert result["type"] is FlowResultType.FORM

    with patch("custom_components.onewire_sysbus.onewirehub.Pi1Wire", FakePi1Wire):
        result = await hass.config_entries.flow.async_configure(
            result["flow_id"], {CONF_MOUNT_DIR: str(tmp_path)}
        )

    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {CONF_MOUNT_DIR: str(tmp_path)}


async def test_user_flow_rejects_missing_directory(
    hass: HomeAssistant, tmp_path: Path
) -> None:
    """A directory that does not exist gives ``invalid_path``."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": "user"}
    )
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_MOUNT_DIR: str(tmp_path / "missing")}
    )

    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "invalid_path"}


async def test_setup_creates_one_sensor_per_probe(
    hass: HomeAssistant, tmp_path: Path
) -> None:
    """Every DS18B20 becomes a temperature sensor; unload works."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        unique_id=str(tmp_path),
        title=str(tmp_path),
        data={CONF_MOUNT_DIR: str(tmp_path)},
    )
    entry.add_to_hass(hass)

    with patch("custom_components.onewire_sysbus.onewirehub.Pi1Wire", FakePi1Wire):
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

        assert entry.state is ConfigEntryState.LOADED
        states = sorted(s.state for s in hass.states.async_all("sensor"))
        assert states == ["-3.0", "21.5"]

        assert await hass.config_entries.async_unload(entry.entry_id)
        await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.NOT_LOADED
