"""Sensor platform for SMA."""

from __future__ import annotations

import uuid

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    PERCENTAGE,
    EntityCategory,
    UnitOfApparentPower,
    UnitOfElectricCurrent,
    UnitOfElectricPotential,
    UnitOfEnergy,
    UnitOfFrequency,
    UnitOfPower,
    UnitOfReactivePower,
    UnitOfTemperature,
    UnitOfTime,
)
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .base_entity import SMAEntity
from .const import DOMAIN, LOGGER
from .coordinator import SMADataCoordinator
from .sma.known_channels import (
    SMAChannelCategory,
    SMACumulativeMode,
    SMADeviceKind,
    SMAUnit,
    get_known_channel,
)
from .sma.model import ComponentInfo
from .util import (
    channel_parts_to_entity_id,
    channel_to_translation_key,
    channel_to_translation_placeholders,
)


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
):
    """Sensor entities setup."""
    coordinator = hass.data[DOMAIN][config_entry.entry_id]
    if not isinstance(coordinator, SMADataCoordinator):
        LOGGER.error(
            "cannot create sensor entities for config entry %s: coordinator is not SMADataCoordinator",
            config_entry.entry_id,
        )
        return

    all_components = coordinator.all_components
    all_measurements = coordinator.all_measurements

    # create entities based on ChannelValues in coordinator.data
    LOGGER.info(
        "creating %s sensor entities, referencing %s components",
        len(all_measurements),
        len(all_components),
    )
    entities = []
    for channel_value in all_measurements:
        component_info = next(
            (
                comp
                for comp in all_components
                if comp.component_id == channel_value.component_id
            ),
            None,
        )
        if component_info is None:
            LOGGER.warning(
                "no component info found for channel %s", channel_value.channel_id
            )
            continue

        entities.append(
            SMASensor(
                coordinator=coordinator,
                channel_id=channel_value.channel_id,
                component_info=component_info,
            )
        )
    async_add_entities(entities)


class SMASensor(SMAEntity, SensorEntity):
    """SMA Sensor class."""

    coordinator: SMADataCoordinator
    component_id: str
    channel_id: str

    enum_values: dict[int, str] | None = None

    def __init__(
        self,
        coordinator: SMADataCoordinator,
        channel_id: str,
        component_info: ComponentInfo,
    ) -> None:
        """Initialize SMA sensor."""
        self.component_id = component_info.component_id
        self.channel_id = channel_id

        # create entity id from device id and channel id
        #
        # NOTE: we do this although homeassistant doesn't really recommend it, because
        # we want to persist the channel id (e.g. "Measurement.GridMs.Hz") in the entity id,
        # and automatic id generation will not do that
        # (instead deriving it from the display name, which becomes unhelpful fast)...
        #
        # NOTE: entity id is generated twice here, once for the actual - user facing - entity id,
        # and a second one for uid generation.
        # this is to ensure that, when updating to the new version of the integration, existing
        # sensors are migrated over correctly and retain their history.
        eid_kwargs = {
            "component_name": component_info.name
            if component_info is not None
            else self.component_id,
            "channel_id": channel_id,
            "kind": "sensor",
        }
        self.entity_id = channel_parts_to_entity_id(
            **eid_kwargs, normalization="default"
        )
        entity_id_for_uid = channel_parts_to_entity_id(
            **eid_kwargs, normalization="old"
        )
        self._attr_unique_id = str(uuid.uuid5(uuid.NAMESPACE_X500, entity_id_for_uid))

        # super handles setting id and device_info for us
        super().__init__(
            coordinator=coordinator,
            channel_id=channel_id,
            component_info=component_info,
        )
        self.__set_description()

    @property
    def available(self) -> bool:  # pyright: ignore[reportIncompatibleVariableOverride] -- FIXME Entity.available and CoordinatorEntity.available are defined incompatible
        """Return if entity is available."""
        return SMAEntity.available.__get__(self)

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        data = self.coordinator.data

        # find the ChannelValues of this sensor
        channel_values = next(
            (
                ch_val
                for ch_val in data
                if ch_val.component_id == self.component_id
                and ch_val.channel_id == self.channel_id
            ),
            None,
        )

        # get latest value
        value = (
            channel_values.latest_value.value if channel_values is not None else None
        )

        # check for fallback value in known_channels for None
        if value is None:
            known_channel = get_known_channel(self.channel_id)
            if known_channel is not None:
                value = known_channel.value_when_none

        # handle enum value
        if self.enum_values is not None:
            # write raw enum value to state attributes
            self._attr_extra_state_attributes = {"enum_value": value}

            # enum values are always ints
            # fallback to raw value if no enum value found or invalid.
            # no value (None) is expected (e.g. channel currently not available) and
            # results in state 'unknown' without logging a warning on every update.
            if value is None:
                pass
            elif isinstance(value, int):
                value = self.enum_values.get(value, None)
            else:
                LOGGER.warning(
                    "enum_values set, but value is not an int: %s (%s)",
                    value,
                    type(value),
                )
                value = None

        # apply new value
        LOGGER.debug("updated %s = %s (%s)", self.entity_id, value, type(value))
        self._attr_native_value = value

        super()._handle_coordinator_update()

    def __set_description(self) -> None:
        """Set entity description using known channels."""
        # get entry for known channel
        known_channel = get_known_channel(self.channel_id)

        # values set by known channel unit
        icon = None
        device_class = None
        unit_of_measurement = None
        state_class = SensorStateClass.MEASUREMENT
        entity_category = None
        suggested_display_precision = None
        if known_channel is not None:
            icon = self.__device_kind_to_icon(known_channel.device_kind)

            (device_class, unit_of_measurement) = (
                self.__channel_to_device_class_and_unit(
                    self.channel_id, known_channel.unit
                )
            )

            state_class = self.__cumulative_mode_to_state_class(
                known_channel.cumulative_mode
            )

            # an energy value that is not a counter (e.g. energy left in the battery)
            # is a stored energy. device class ENERGY only allows TOTAL / TOTAL_INCREASING.
            if (
                device_class == SensorDeviceClass.ENERGY
                and state_class == SensorStateClass.MEASUREMENT
            ):
                device_class = SensorDeviceClass.ENERGY_STORAGE

            # codes are not measurements, so no long-term statistics should be kept
            if known_channel.unit == SMAUnit.CODE:
                state_class = None

            suggested_display_precision = self.__unit_to_display_precision(
                known_channel.unit
            )

            entity_category = (
                EntityCategory.DIAGNOSTIC
                if known_channel.category == SMAChannelCategory.DIAGNOSTIC
                else None
            )

            # set enum_values if known channel is UNIT_ENUM
            if known_channel.unit == SMAUnit.ENUM:
                self.enum_values = known_channel.enum_values
                if self.enum_values is None:
                    LOGGER.warning(
                        "unit ENUM set, but enum_values is None: %s", self.channel_id
                    )
                    self.enum_values = {}

                # for enum sensors, options attribute should be a list of
                # all possible values. multiple SMA values may map to the same option.
                self._attr_options = list(dict.fromkeys(self.enum_values.values()))

            # device class ENUM requires state class to be None
            if device_class == SensorDeviceClass.ENUM:
                state_class = None

            LOGGER.debug(
                "configuring %s@%s using known channel:"
                "icon=%s, device_class=%s, unit_of_measurement=%s, state_class=%s, entity_category=%s, suggested_display_precision=%s",
                self.component_id,
                self.channel_id,
                icon,
                device_class,
                unit_of_measurement,
                state_class,
                entity_category,
                suggested_display_precision,
            )
        else:
            LOGGER.debug(
                "configuring %s@%s as generic sensor",
                self.component_id,
                self.channel_id,
            )

        # assume all channels in known_channels have a translation.
        # if a sensor is setup with a translation key that does not exist, the UI will show 'None'.
        # this setup makes it so any known channel will show with a nice translation, and any
        # unknown channel will show the SMA channel id as its name, with the option for the user to rename it.
        is_known_channel = known_channel is not None
        translation_key = channel_to_translation_key(self.channel_id)

        self.entity_description = SensorEntityDescription(
            key=translation_key,
            translation_key=translation_key if is_known_channel else None,
            name=self.channel_id if not is_known_channel else None,
            icon=icon,
            device_class=device_class,
            native_unit_of_measurement=unit_of_measurement,
            state_class=state_class,
            suggested_display_precision=suggested_display_precision,
            entity_registry_enabled_default=is_known_channel,
            entity_category=entity_category,
        )

        # required for using translation_key
        self._attr_has_entity_name = is_known_channel

        # array channels include their index in the name (e.g. "DC Power 0")
        if is_known_channel:
            self._attr_translation_placeholders = channel_to_translation_placeholders(
                self.channel_id
            )

    def __device_kind_to_icon(self, device_kind: SMADeviceKind) -> str:
        """SMADeviceKind to mdi icon."""
        if device_kind == SMADeviceKind.GRID:
            return "mdi:transmission-tower"
        if device_kind == SMADeviceKind.BATTERY:
            return "mdi:battery"
        if device_kind == SMADeviceKind.PV:
            return "mdi:solar-panel"

        # SMADeviceKind.OTHER
        return "mdi:flash"

    def __channel_to_device_class_and_unit(
        self, channel_id: str, channel_unit: SMAUnit
    ) -> tuple[SensorDeviceClass | None, str | None]:
        """
        SMAUnit to device_class and unit_of_measurement.

        :return: (device_class, unit_of_measurement):
            device_class is None for where no device_class is available
            unit_of_measurement is None for plain numbers without unit
        """
        # special handling:
        if channel_id == "Measurement.Bat.ChaStt":
            # battery SoC has its own device class
            return (SensorDeviceClass.BATTERY, PERCENTAGE)
        # handle by channel unit
        if channel_unit == SMAUnit.VOLT:
            return (SensorDeviceClass.VOLTAGE, UnitOfElectricPotential.VOLT)
        if channel_unit == SMAUnit.AMPERE:
            return (SensorDeviceClass.CURRENT, UnitOfElectricCurrent.AMPERE)
        if channel_unit == SMAUnit.WATT:
            return (SensorDeviceClass.POWER, UnitOfPower.WATT)
        if channel_unit == SMAUnit.WATT_HOUR:
            return (SensorDeviceClass.ENERGY, UnitOfEnergy.WATT_HOUR)
        if channel_unit == SMAUnit.CELSIUS:
            return (SensorDeviceClass.TEMPERATURE, UnitOfTemperature.CELSIUS)
        if channel_unit == SMAUnit.HERTZ:
            return (SensorDeviceClass.FREQUENCY, UnitOfFrequency.HERTZ)
        if channel_unit == SMAUnit.VOLT_AMPERE_REACTIVE:
            return (
                SensorDeviceClass.REACTIVE_POWER,
                UnitOfReactivePower.VOLT_AMPERE_REACTIVE,
            )
        if channel_unit == SMAUnit.VOLT_AMPERE:
            return (SensorDeviceClass.APPARENT_POWER, UnitOfApparentPower.VOLT_AMPERE)
        if channel_unit == SMAUnit.AMPERE_HOUR:
            # homeassistant has no device class for electric charge
            return (None, "Ah")
        if channel_unit == SMAUnit.SECONDS:
            return (SensorDeviceClass.DURATION, UnitOfTime.SECONDS)
        if channel_unit == SMAUnit.PERCENT:
            return (None, PERCENTAGE)
        if channel_unit == SMAUnit.POWER_FACTOR:
            return (SensorDeviceClass.POWER_FACTOR, None)
        if channel_unit == SMAUnit.ENUM:
            return (SensorDeviceClass.ENUM, None)

        # fallback to PLAIN_NUMBER
        return (None, None)

    def __cumulative_mode_to_state_class(
        self, cumulative_mode: SMACumulativeMode | None
    ) -> SensorStateClass:
        """SMACumulativeMode to SensorStateClass."""
        # counters only ever increase
        if cumulative_mode == SMACumulativeMode.COUNTER:
            return SensorStateClass.TOTAL_INCREASING

        # total only ever increases
        if cumulative_mode == SMACumulativeMode.TOTAL:
            return SensorStateClass.TOTAL_INCREASING

        # min / max values (e.g. maximum battery temperature) are measurements.
        # homeassistant does not allow state class TOTAL for e.g. temperature or voltage
        return SensorStateClass.MEASUREMENT

    def __unit_to_display_precision(self, unit: SMAUnit) -> int | None:
        """SMAUnit to display precision."""
        if (
            unit == SMAUnit.WATT
            or unit == SMAUnit.WATT_HOUR
            or unit == SMAUnit.VOLT_AMPERE_REACTIVE
            or unit == SMAUnit.VOLT_AMPERE
            or unit == SMAUnit.AMPERE_HOUR
            or unit == SMAUnit.SECONDS
        ):
            # display no decimal places
            return 0

        if unit == SMAUnit.CELSIUS or unit == SMAUnit.VOLT:
            # display one decimal place
            return 1

        if (
            unit == SMAUnit.PERCENT
            or unit == SMAUnit.POWER_FACTOR
            or unit == SMAUnit.AMPERE
            or unit == SMAUnit.HERTZ
        ):
            # display two decimal places
            return 2

        # PLAIN_NUMBER or ENUM
        return None
