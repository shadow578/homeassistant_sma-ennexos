"""SMA known channels."""

from enum import Enum

from attr import dataclass

from custom_components.sma_ennexos.sma.model import SMAValue


class SMAUnit(str, Enum):
    """SMA known channel units."""

    # a generic, plain number
    PLAIN_NUMBER = "plain_number"
    VOLT = "volt"
    AMPERE = "ampere"
    WATT = "watt"
    WATT_HOUR = "watt_hour"
    CELSIUS = "celsius"
    HERTZ = "hertz"
    VOLT_AMPERE_REACTIVE = "volt_ampere_reactive"
    VOLT_AMPERE = "volt_ampere"
    AMPERE_HOUR = "ampere_hour"
    SECONDS = "seconds"
    PERCENT = "percent"
    POWER_FACTOR = "power_factor"

    # SMA enum, value keys defined in KnownChannel enum_values dict
    ENUM = "enum"

    # a numeric SMA code that cannot sensibly be mapped to an enum (e.g. country
    # dataset, event message id or a bit field). shown as-is, without statistics.
    CODE = "code"


class SMADeviceKind(str, Enum):
    """SMA known channel device kinds."""

    GRID = "GRID"
    BATTERY = "BATTERY"
    PV = "PV"
    OTHER = "OTHER"


class SMACumulativeMode(str, Enum):
    """SMA known channel cumulative modes."""

    # increasing counter value, e.g. error count, operating time
    COUNTER = "COUNTER"

    # total value, e.g. pv yield
    TOTAL = "TOTAL"

    # minimum measurement, e.g. minimum temperature
    MINIMUM = "MINIMUM"

    # maximum measurement, e.g. maximum temperature
    MAXIMUM = "MAXIMUM"


class SMAChannelCategory(str, Enum):
    """SMA known channel categories."""

    # a operational value, e.g. inverter power
    OPERATIONAL = "OPERATIONAL"

    # a diagnostic value, e.g. temperature, status or error count
    DIAGNOSTIC = "DIAGNOSTIC"


__CONNECTION_STATUS_ENUM_VALUES = {
    55: "communication_error",
    303: "off",
    307: "ok",
    455: "warning",
}

__HEALTH_ENUM_VALUES = {
    **__CONNECTION_STATUS_ENUM_VALUES,
    35: "fault",
}

__COMMON_ENUM_VALUES = {
    **__HEALTH_ENUM_VALUES,
    304: "island_operation",
    305: "island_operation",
    306: "island_operation",
    308: "on",
    309: "operating",
    311: "open",
    312: "phase_assignment",
    313: "island_operation",
    314: "maximum_active_power",
    315: "maximum_active_power_output",
    316: "active_power_setpoint_operating_mode",
    318: "overload",
    319: "overtemperature",
    454: "calibration",
    456: "waiting_for_dc_start_condition",
    457: "waiting_for_grid_voltage",
}

# NOTE: the enum values below were taken from the SMA localization tables (tag ids).
# values marked as "seen" were observed on a Sunny Tripower Hybrid X 12 (issue #146),
# the remaining values are plausible states of the same channel but not validated.

__BATTERY_OPERATING_STATUS_ENUM_VALUES = {
    303: "off",
    2289: "charge_battery",
    2290: "discharge_battery",
    2291: "battery_standby",
    2292: "charge_battery",  # seen
    2293: "discharge_battery",  # seen
    2294: "battery_management_update",
    2295: "battery_management_update_failed",
    2296: "new_battery_detected",
}

__ON_OFF_ENUM_VALUES = {
    303: "off",  # seen
    308: "on",
}

__BACKUP_STATUS_ENUM_VALUES = {
    303: "off",
    1440: "grid_mode",  # seen
    1441: "offgrid_operation",
    1462: "backup_not_available",
    1854: "backup_operation",
}

__DERATING_REASON_ENUM_VALUES = {
    557: "overtemperature",
    884: "not_active",  # seen
    1704: "max_power",
    1705: "frequency_deviation",
    1706: "pv_current",
    3520: "voltage_deviation",
    3552: "ac_current_limitation",
    3553: "max_apparent_power",
}

__GRID_RELAY_STATUS_ENUM_VALUES = {
    51: "closed",  # seen
    311: "open",
}

__GENERAL_OPERATING_STATUS_ENUM_VALUES = {
    303: "off",
    569: "activated",  # seen
    1295: "standby",
    1795: "locked",
}

__PLANT_MAINS_CONNECTION_ENUM_VALUES = {
    1779: "separated",
    1780: "public_grid",  # seen
    1781: "island_grid",
}

__BLOCK_STATUS_ENUM_VALUES = {
    302: "none",  # seen
    1795: "locked",
    1796: "blocked_after_error",
}

__OPERATING_STATUS_ENUM_VALUES = {
    295: "mpp",  # seen
    381: "stop",
    443: "constant_voltage",
    1392: "fault",
    1393: "waiting_for_pv_voltage",
    1467: "start",
    1469: "shut_down",
    1480: "waiting_for_utility",
    1855: "stand_alone_operation",
    2119: "derating",
}

__STANDBY_STATUS_ENUM_VALUES = {
    302: "none",  # seen
    1295: "standby",
}

__EXCITATION_TYPE_ENUM_VALUES = {
    1041: "overexcited",  # seen
    1042: "underexcited",
}

__UPDATE_STATUS_ENUM_VALUES = {
    302: "none",  # seen
    595: "update_successful",
    596: "update_failed",
    1238: "update_started",
    5448: "update_in_progress",
}

__WIFI_SCAN_STATUS_ENUM_VALUES = {
    3366: "no_scan_completed",  # seen
    3367: "scan_active",
    3368: "scan_failed",
    3369: "scan_successful",
}

__WIFI_ANTENNA_TYPE_ENUM_VALUES = {
    3326: "internal_antenna",  # seen
    3327: "external_antenna",
}

__WIFI_CONNECTION_STATUS_ENUM_VALUES = {
    **__HEALTH_ENUM_VALUES,  # 303 seen
    1725: "no_connection",
}

__SOFT_ACCESS_POINT_STATUS_ENUM_VALUES = {
    303: "off",  # seen
    307: "ok",
    308: "on",
}

# NOTE: the enum values below were observed on a Sunny Tripower Hybrid X 10 system.
# only values marked as "seen" are validated.

__EMS_STRATEGY_ENUM_VALUES = {
    6646: "battery_reserve_from_pv_excess",  # seen
}

__EMS_SOURCE_ENUM_VALUES = {
    6629: "local_energy_management",  # seen
}

__YES_NO_ENUM_VALUES = {
    1129: "yes",
    1130: "no",  # seen
}


@dataclass
class KnownChannelEntry:
    """Entry in the __KNOWN_CHANNELS dict."""

    # kind of device this channel belongs to
    device_kind: SMADeviceKind

    # unit of the channel value
    unit: SMAUnit

    # optional cumulative mode
    cumulative_mode: SMACumulativeMode | None = None

    # optional category of the channel
    category: SMAChannelCategory = SMAChannelCategory.OPERATIONAL

    # optional list of enum values, only with unit=SMAUnit.ENUM
    enum_values: dict[int, str] | None = None

    # optional value when the channel is not available.
    # for enum values, this is the numeric index
    value_when_none: SMAValue | None = None


__KNOWN_CHANNELS: dict[
    str,
    KnownChannelEntry,
] = {
    "Measurement.GridMs.TotVAr": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.GridMs.TotVAr.Pv": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.GridMs.TotW": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.GridMs.TotW.Pv": KnownChannelEntry(
        device_kind=SMADeviceKind.PV,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.Inverter.CurWCtlNom": KnownChannelEntry(
        device_kind=SMADeviceKind.PV, unit=SMAUnit.PERCENT
    ),
    "Measurement.Inverter.WAval": KnownChannelEntry(
        device_kind=SMADeviceKind.PV, unit=SMAUnit.WATT
    ),
    "Measurement.Metering.GridMs.TotWIn.Bat": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.Metering.GridMs.TotWOut.Bat": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.Metering.GridMs.TotWhIn.Bat": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.GridMs.TotWhOut.Bat": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.PCCMs.PlntA.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.Metering.PCCMs.PlntA.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.Metering.PCCMs.PlntA.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.Metering.PCCMs.PlntCsmpW": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.WATT
    ),
    "Measurement.Metering.PCCMs.PlntCsmpWh": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.PCCMs.PlntPF": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.POWER_FACTOR,
    ),
    "Measurement.Metering.PCCMs.PlntPhV.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.PCCMs.PlntPhV.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.PCCMs.PlntPhV.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.PCCMs.PlntVAr": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.PCCMs.PlntVAr.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.PCCMs.PlntVAr.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.PCCMs.PlntVAr.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.PCCMs.PlntW": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.Metering.PCCMs.PlntW.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.Metering.PCCMs.PlntW.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.Metering.PCCMs.PlntW.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.Metering.PCCMs.PlntWh": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.TotWhOut.Pv": KnownChannelEntry(
        device_kind=SMADeviceKind.PV,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.TotFeedTms": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.SECONDS,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.TotOpTms": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.SECONDS,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.TotWhIn": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.TotWhOut": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Operation.CurAvailPlnt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PERCENT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.CurAvailVArOvExt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Operation.CurAvailVArOvExtNom": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Operation.CurAvailVArUnExt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Operation.CurAvailVArUnExtNom": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Operation.Health": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__COMMON_ENUM_VALUES,  # TODO: Measurement.Operation.Health enum_values may be partially incorrect, only [55, 307, 455] are validated
    ),
    "Measurement.Operation.WMaxInLimNom": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Operation.WMaxLimNom": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Operation.WMinInLimNom": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Operation.WMinLimNom": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Metering.GridMs.A.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.Metering.GridMs.A.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.Metering.GridMs.A.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.Metering.GridMs.PhV.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.Metering.GridMs.PhV.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.Metering.GridMs.PhV.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.Metering.GridMs.TotPF": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.POWER_FACTOR,
    ),
    "Measurement.Metering.GridMs.TotVA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.Metering.GridMs.TotVAr": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.GridMs.TotWIn": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.Metering.GridMs.TotWOut": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.Metering.GridMs.TotWhIn": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.GridMs.TotWhOut": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Metering.GridMs.VA.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.Metering.GridMs.VA.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.Metering.GridMs.VA.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.Metering.GridMs.VAr.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.GridMs.VAr.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.GridMs.VAr.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.Metering.GridMs.W.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.WATT
    ),
    "Measurement.Metering.GridMs.W.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.WATT
    ),
    "Measurement.Metering.GridMs.W.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.WATT
    ),
    "Measurement.Bat.Amp": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.AMPERE
    ),
    "Measurement.Bat.Amp[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.AMPERE
    ),
    "Measurement.Bat.AvailBatChrgWh": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.WATT_HOUR
    ),
    "Measurement.Bat.AvailBatDschWh": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.WATT_HOUR
    ),
    "Measurement.Bat.CelVolMax[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.Bat.CelVolMin[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.Bat.CelVolSum[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.Bat.ChaAmpSptDmd[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.AMPERE
    ),
    "Measurement.Bat.ChaStt": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Bat.ChaSttArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.PERCENT
    ),
    "Measurement.Bat.ChaVolSptDmd[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.Bat.Diag.ActlCapacNom": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PERCENT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.Diag.CapacThrpCnt": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.Diag.ChaAMax": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.AMPERE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.Diag.CntErrOvV": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.Bat.Diag.CntWrnOvV": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.Bat.Diag.CntWrnSOCLo": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.Bat.Diag.DschAMax": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.AMPERE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.Diag.StatTm": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.SECONDS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.Diag.TmpValMax": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.MAXIMUM,
    ),
    "Measurement.Bat.Diag.TmpValMin": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.MINIMUM,
    ),
    "Measurement.Bat.Diag.TotAhIn": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.AMPERE_HOUR,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Bat.Diag.TotAhOut": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.AMPERE_HOUR,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Bat.Diag.VolMax": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.VOLT,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.MAXIMUM,
    ),
    "Measurement.Bat.Diag.VolMax[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.VOLT,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.MAXIMUM,
    ),
    "Measurement.Bat.DschAmpSptDmd[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.AMPERE
    ),
    "Measurement.Bat.DschVolSptDmd[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.Bat.OpStt[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.ENUM,
        enum_values=__BATTERY_OPERATING_STATUS_ENUM_VALUES,
    ),
    "Measurement.Bat.OpTms[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.SECONDS,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Bat.TmpVal": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.TmpVal[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.Vol": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.Bat.Vol[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.VOLT
    ),
    "Measurement.BatChrg.ActBatChrg": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatChrg.ActBatChrgArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatChrg.BatChrg": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatChrg.BatChrgArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatChrg.CurBatCha": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.WATT
    ),
    "Measurement.BatChrg.CurBatChaArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.WATT
    ),
    "Measurement.BatDsch.ActBatDsch": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatDsch.ActBatDschArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatDsch.BatDsch": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatDsch.BatDschArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.BatDsch.CurBatDsch": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.WATT
    ),
    "Measurement.BatDsch.CurBatDschArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY, unit=SMAUnit.WATT
    ),
    "Measurement.Coolsys.Inverter.TmpVal": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Coolsys.Inverter.TmpVal[]": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Coolsys.Tr.TmpVal": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.EpsMs.Amp": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.EpsMs.Vol": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.EpsMs.Watt": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.WATT
    ),
    "Measurement.ExtGridMs.A.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.ExtGridMs.A.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.ExtGridMs.A.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.ExtGridMs.Hz": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.HERTZ,
    ),
    "Measurement.ExtGridMs.HzMax": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.HERTZ,
        cumulative_mode=SMACumulativeMode.MAXIMUM,
    ),
    "Measurement.ExtGridMs.HzMin": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.HERTZ,
        cumulative_mode=SMACumulativeMode.MINIMUM,
    ),
    "Measurement.ExtGridMs.PhV.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.ExtGridMs.PhV.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.ExtGridMs.PhV.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.ExtGridMs.TotA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.ExtGridMs.TotVAr": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.ExtGridMs.TotW": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
        value_when_none=0,
    ),
    "Measurement.ExtGridMs.TotWhIn": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.ExtGridMs.TotWhOut": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.ExtGridMs.VAr.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.ExtGridMs.VAr.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.ExtGridMs.VAr.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.ExtGridMs.W.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.ExtGridMs.W.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.ExtGridMs.W.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.GridMs.A.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.GridMs.A.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.GridMs.A.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.AMPERE
    ),
    "Measurement.GridMs.Hz": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.HERTZ
    ),
    "Measurement.GridMs.PhV.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.GridMs.PhV.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.GridMs.PhV.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID, unit=SMAUnit.VOLT
    ),
    "Measurement.GridMs.TotPFPrc": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.POWER_FACTOR,
    ),
    "Measurement.GridMs.TotPFEEI": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.POWER_FACTOR,
    ),
    "Measurement.DcMs.Vol[]": KnownChannelEntry(
        device_kind=SMADeviceKind.PV, unit=SMAUnit.VOLT
    ),
    "Measurement.DcMs.Amp[]": KnownChannelEntry(
        device_kind=SMADeviceKind.PV, unit=SMAUnit.AMPERE
    ),
    "Measurement.DcMs.Watt[]": KnownChannelEntry(
        device_kind=SMADeviceKind.PV, unit=SMAUnit.WATT
    ),
    "Measurement.DcMs.TotDcEnCntWh[]": KnownChannelEntry(
        device_kind=SMADeviceKind.PV,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.MltFncSw.SttMstr": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        enum_values=__COMMON_ENUM_VALUES,  # TODO: Measurement.MltFncSw.SttMstr enum_values may be partially incorrect, only [303] are validated
    ),
    "Measurement.PvGen.PvW": KnownChannelEntry(
        device_kind=SMADeviceKind.PV, unit=SMAUnit.WATT
    ),
    "Measurement.PvGen.PvWh": KnownChannelEntry(
        device_kind=SMADeviceKind.PV,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Portal.EnnexOS.ConnStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__CONNECTION_STATUS_ENUM_VALUES,  # TODO: Measurement.Portal.EnnexOS.ConnStt enum_values may be partially incorrect, only [307] are validated
    ),
    "Measurement.WebConn.Stt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__CONNECTION_STATUS_ENUM_VALUES,  # TODO: Measurement.WebConn.Stt enum_values may be partially incorrect, only [307] are validated
    ),
    # Sunny Tripower Hybrid X (issue #146)
    "Measurement.GridMs.PhV.phsA2B": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.GridMs.PhV.phsB2C": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.GridMs.PhV.phsC2A": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.GridMs.TotA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.AMPERE,
    ),
    "Measurement.GridMs.TotVA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.GridMs.VA.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.GridMs.VA.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.GridMs.VA.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE,
    ),
    "Measurement.GridMs.VAr.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.GridMs.VAr.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.GridMs.VAr.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT_AMPERE_REACTIVE,
    ),
    "Measurement.GridMs.W.phsA": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.GridMs.W.phsB": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.GridMs.W.phsC": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.GridMs.TotPFExt": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__EXCITATION_TYPE_ENUM_VALUES,
    ),
    "Measurement.GridMs.GriTyp": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.GridGuard.Cntry": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Metering.DyWhOut": KnownChannelEntry(
        device_kind=SMADeviceKind.PV,
        unit=SMAUnit.WATT_HOUR,
        cumulative_mode=SMACumulativeMode.TOTAL,
    ),
    "Measurement.Bat.Diag.ActlCapacNomArr[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.PERCENT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.RemCtl.RemCtlStt[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__ON_OFF_ENUM_VALUES,
    ),
    "Measurement.Bat.TmpValMax[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Bat.TmpValMin[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.CELSIUS,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.Bat.Health": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__HEALTH_ENUM_VALUES,
    ),
    "Measurement.Operation.Bat.Health[]": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__HEALTH_ENUM_VALUES,
    ),
    "Measurement.Operation.BckStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        enum_values=__BACKUP_STATUS_ENUM_VALUES,
    ),
    "Measurement.Operation.DrtStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__DERATING_REASON_ENUM_VALUES,
    ),
    "Measurement.Operation.Evt.Dsc": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.Evt.Msg": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.Evt.EvtNo": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.EvtCntUsr": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.Operation.GriSwStt": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__GRID_RELAY_STATUS_ENUM_VALUES,
    ),
    "Measurement.Operation.HealthStt.Alm": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.WATT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.HealthStt.Ok": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.WATT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.HealthStt.Wrn": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.WATT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.OpStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        enum_values=__GENERAL_OPERATING_STATUS_ENUM_VALUES,
    ),
    "Measurement.Operation.PvGriConn": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__PLANT_MAINS_CONNECTION_ENUM_VALUES,
    ),
    "Measurement.Operation.RstrLokStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__BLOCK_STATUS_ENUM_VALUES,
    ),
    "Measurement.Operation.RunStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        enum_values=__OPERATING_STATUS_ENUM_VALUES,
    ),
    "Measurement.Operation.StandbyStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__STANDBY_STATUS_ENUM_VALUES,
    ),
    "Measurement.Operation.WRedEx": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.InOut.GI1": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.InOut.GO1": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Spdwr.ComSocA.Stt[]": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__HEALTH_ENUM_VALUES,
    ),
    "Measurement.Upd.Stt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__UPDATE_STATUS_ENUM_VALUES,
    ),
    "Measurement.Wl.AcqStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__WIFI_SCAN_STATUS_ENUM_VALUES,
    ),
    "Measurement.Wl.AntMod": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__WIFI_ANTENNA_TYPE_ENUM_VALUES,
    ),
    "Measurement.Wl.ConnStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__WIFI_CONNECTION_STATUS_ENUM_VALUES,
    ),
    "Measurement.Wl.SigPwr": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PERCENT,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Wl.SoftAcsConnStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__SOFT_ACCESS_POINT_STATUS_ENUM_VALUES,
    ),
    # Sunny Tripower Hybrid X 10
    "Measurement.Inverter.CurWCtlDrkNom": KnownChannelEntry(
        device_kind=SMADeviceKind.PV,
        unit=SMAUnit.PERCENT,
    ),
    "Measurement.Metering.PCCMs.PlntHz": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.HERTZ,
    ),
    "Measurement.Operation.Dmd.WCtl": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.WATT,
    ),
    "Measurement.Operation.EMS.CurStrat": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        enum_values=__EMS_STRATEGY_ENUM_VALUES,  # TODO: Measurement.Operation.EMS.CurStrat enum_values are incomplete, only [6646] are known
    ),
    "Measurement.Operation.EMS.EMSSrc": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__EMS_SOURCE_ENUM_VALUES,  # TODO: Measurement.Operation.EMS.EMSSrc enum_values are incomplete, only [6629] are known
    ),
    "Measurement.Operation.EMS.Health": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__HEALTH_ENUM_VALUES,  # TODO: Measurement.Operation.EMS.Health enum_values may be partially incorrect, only [455] are validated
    ),
    "Measurement.Operation.NbrQodStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.NbrRunStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.NbrStopStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.NbrWaitStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Operation.VArCtlVol.VolPu": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.PLAIN_NUMBER,  # TODO: Measurement.Operation.VArCtlVol.VolPu unit unknown, not found in CSV
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Plnt.CapacRtgWh": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.Plnt.Frs.Aval": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__YES_NO_ENUM_VALUES,
    ),
    "Measurement.Plnt.TotAvalCha": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
    ),
    "Measurement.Plnt.TotAvalDsch": KnownChannelEntry(
        device_kind=SMADeviceKind.BATTERY,
        unit=SMAUnit.WATT_HOUR,
    ),
    "Measurement.PlntCtl.ActPwrCtlStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__ON_OFF_ENUM_VALUES,
    ),
    "Measurement.PlntCtl.DevMsTmOutDetCnt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.PlntCtl.ExPlntCtlTmOutDetCnt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.PlntCtl.GnErrReas": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.CODE,
        category=SMAChannelCategory.DIAGNOSTIC,
    ),
    "Measurement.PlntCtl.GridMsTmOutDetCnt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.PLAIN_NUMBER,
        category=SMAChannelCategory.DIAGNOSTIC,
        cumulative_mode=SMACumulativeMode.COUNTER,
    ),
    "Measurement.PlntCtl.ReactPwrCtlStt": KnownChannelEntry(
        device_kind=SMADeviceKind.OTHER,
        unit=SMAUnit.ENUM,
        category=SMAChannelCategory.DIAGNOSTIC,
        enum_values=__ON_OFF_ENUM_VALUES,
    ),
    # SMA Energy Meter
    "Measurement.Metering.GridMs.AvgPF": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.POWER_FACTOR,
    ),
    "Measurement.Metering.GridMs.Hz": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.HERTZ,
    ),
    "Measurement.Metering.GridMs.PhV.AvgLL": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.GridMs.PhV.MaxLL": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.GridMs.PhV.phsA2B": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.GridMs.PhV.phsB2C": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
    "Measurement.Metering.GridMs.PhV.phsC2A": KnownChannelEntry(
        device_kind=SMADeviceKind.GRID,
        unit=SMAUnit.VOLT,
    ),
}


def get_known_channel(channel_id: str) -> KnownChannelEntry | None:
    """
    Get known channel by channel_id.

    this function handles array channels with arbitrary index automatically.
    """
    # replace array index brackets with empty brackets
    if channel_id.endswith("]"):
        bracket_start = channel_id.rfind("[")
        channel_id = f"{channel_id[0:bracket_start]}[]"

    # get known channel
    return __KNOWN_CHANNELS.get(channel_id, None)
