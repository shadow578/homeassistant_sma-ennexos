from typing import Any

from homeassistant import config_entries
from homeassistant.core import HomeAssistant


class MockConfigEntry(config_entries.ConfigEntry):
    def __init__(
        self,
        *,
        data: dict[str, Any] | None = ...,
        domain: str = ...,
        entry_id: str | None = ...,
    ) -> None: ...

    def add_to_hass(self, hass: HomeAssistant) -> None: ...
