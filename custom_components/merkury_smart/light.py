"""Merkury Smart light platform."""

from __future__ import annotations

from typing import Any

from homeassistant.components.light import ColorMode, LightEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .config_flow import async_get_device_entries
from .const import (
    CONF_DEVICE_CLASS,
    CONF_DEVICE_ID,
    CONF_MODEL,
    CONF_NAME,
    DEVICE_CLASS_LIGHT,
    DOMAIN,
)
from .coordinator import MerkuryCoordinator
from .entity import MerkuryEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: MerkuryCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[MerkuryLight] = []

    for device in await async_get_device_entries(hass, entry):
        if device.get(CONF_DEVICE_CLASS) != DEVICE_CLASS_LIGHT:
            continue
        entities.append(
            MerkuryLight(
                coordinator=coordinator,
                device_id=device[CONF_DEVICE_ID],
                name=device[CONF_NAME],
                model=device.get(CONF_MODEL),
            )
        )

    async_add_entities(entities)


class MerkuryLight(MerkuryEntity, LightEntity):
    """Representation of a Merkury smart bulb or strip.

    Only on/off is implemented today. Home Assistant rejects combining
    ColorMode.BRIGHTNESS with ColorMode.COLOR_TEMP, which previously
    prevented the light entity from being added (users only saw Restart).
    """

    _attr_supported_color_modes = {ColorMode.ONOFF}
    _attr_color_mode = ColorMode.ONOFF

    def __init__(
        self,
        coordinator: MerkuryCoordinator,
        device_id: str,
        name: str,
        *,
        model: str | None = None,
    ) -> None:
        super().__init__(coordinator, device_id, name, model=model)
        self._attr_unique_id = f"{device_id}_light"
        self._attr_name = None

    @property
    def is_on(self) -> bool:
        power = self.power_on
        return bool(power) if power is not None else False

    @property
    def color_mode(self) -> ColorMode | None:
        return ColorMode.ONOFF if self.is_on else None

    @property
    def available(self) -> bool:
        state = self.device_state
        if state.get("online") is False:
            return False
        return super().available

    async def async_turn_on(self, **kwargs: Any) -> None:
        # Brightness/color control via settings API is not implemented yet.
        await self.async_set_power(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.async_set_power(False)
