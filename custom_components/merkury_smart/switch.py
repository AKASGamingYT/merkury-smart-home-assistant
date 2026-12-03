"""Merkury Smart switch platform."""

from __future__ import annotations

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .config_flow import async_get_device_entries
from .const import CONF_DEVICE_CLASS, CONF_DEVICE_ID, CONF_MODEL, CONF_NAME, DEVICE_CLASS_SWITCH, DOMAIN
from .coordinator import MerkuryCoordinator
from .entity import MerkuryEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: MerkuryCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[SwitchEntity] = []

    for device in await async_get_device_entries(hass, entry):
        if device.get(CONF_DEVICE_CLASS) != DEVICE_CLASS_SWITCH:
            continue
        device_id = device[CONF_DEVICE_ID]
        main = MerkurySwitch(
            coordinator=coordinator,
            device_id=device_id,
            name=device[CONF_NAME],
            model=device.get(CONF_MODEL),
        )
        entities.append(main)

        # Multi-outlet strips: first outlet stays on the main entity,
        # the rest get their own switch entities.
        state = (coordinator.data or {}).get(device_id) or {}
        switches = (state.get("raw") or {}).get("switches") or []
        if len(switches) > 1:
            main._attr_name = "Outlet 1"
            for index in range(1, len(switches)):
                entities.append(
                    MerkuryOutletSwitch(
                        coordinator=coordinator,
                        device_id=device_id,
                        name=device[CONF_NAME],
                        model=device.get(CONF_MODEL),
                        index=index,
                    )
                )

    async_add_entities(entities)


class MerkurySwitch(MerkuryEntity, SwitchEntity):
    """Representation of a Merkury smart plug or switch."""

    def __init__(
        self,
        coordinator: MerkuryCoordinator,
        device_id: str,
        name: str,
        *,
        model: str | None = None,
    ) -> None:
        super().__init__(coordinator, device_id, name, model=model)
        self._attr_unique_id = f"{device_id}_switch"
        self._attr_name = None

    @property
    def is_on(self) -> bool:
        power = self.power_on
        return bool(power) if power is not None else False

    @property
    def available(self) -> bool:
        state = self.device_state
        if state.get("online") is False:
            return False
        return super().available

    async def async_turn_on(self, **kwargs) -> None:
        await self.async_set_power(True)

    async def async_turn_off(self, **kwargs) -> None:
        await self.async_set_power(False)


class MerkuryOutletSwitch(MerkuryEntity, SwitchEntity):
    """One individually controlled outlet (2+) on a multi-outlet strip."""

    def __init__(
        self,
        coordinator: MerkuryCoordinator,
        device_id: str,
        name: str,
        *,
        model: str | None = None,
        index: int,
    ) -> None:
        super().__init__(coordinator, device_id, name, model=model)
        self._index = index
        self._attr_unique_id = f"{device_id}_outlet_{index}"
        self._attr_name = f"Outlet {index + 1}"

    @property
    def is_on(self) -> bool:
        outlets = self.device_state.get("outlets") or {}
        return bool(outlets.get(self._index, False))

    @property
    def available(self) -> bool:
        if self.device_state.get("online") is False:
            return False
        return super().available

    async def async_turn_on(self, **kwargs) -> None:
        await self.coordinator.set_outlet_power(self._device_id, self._index, True)

    async def async_turn_off(self, **kwargs) -> None:
        await self.coordinator.set_outlet_power(self._device_id, self._index, False)
