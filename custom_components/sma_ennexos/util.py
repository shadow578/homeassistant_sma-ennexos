"""integration utilities."""

from typing import Literal


def __normalize_for_id_old(s: str) -> str:
    """Normalize a string for use in an entity id or translation key."""
    # lower case
    s = s.lower()

    # replace "delimiting characters" and spaces with underscores
    for c in " -.:":
        s = s.replace(c, "_")

    # remove all non-alphanumeric characters except underscores
    s = "".join(c if c.isalnum() or c == "_" else "" for c in s)

    # trim underscores from start and end
    s = s.strip("_")

    # remove all occurrences of multiple underscores
    while "__" in s:
        s = s.replace("__", "_")

    return s


def __normalize_for_id(s: str) -> str:
    """Normalize a string for use in an entity id or translation key."""
    s = __normalize_for_id_old(s)

    # replace umlauts with ascii equivalents
    UMLAUT_REPLACEMENTS = {
        "ä": "ae",
        "ö": "oe",
        "ü": "ue",
        "ß": "ss",
    }
    for umlaut, replacement in UMLAUT_REPLACEMENTS.items():
        s = s.replace(umlaut, replacement)

    # filter to only allow allowed characters (a-z, 0-9, and underscore)
    def is_allowed_char(c: str) -> bool:
        return ("0" <= c <= "9") or ("a" <= c <= "z") or c == "_"

    s = "".join(c if is_allowed_char(c) else "" for c in s)

    # remove all occurrences of multiple underscores
    while "__" in s:
        s = s.replace("__", "_")

    return s


def channel_parts_to_entity_id(
    component_name: str,
    channel_id: str,
    kind: str,
    normalization: Literal["old"] | Literal["default"] = "default",
) -> str:
    """
    Convert a channel_id and component_id to an entity id.

    :param component_name: The name or id of the component.
    :param channel_id: The channel_id of the channel.
    :param kind: The kind of entity. e.g. sensor, binary_sensor, etc.
    :param normalization: The normalization method to use. "old" matches sma-ennexos behavior up to 2.1.4, while "default" handles umlauts correctly.
    this option was added *ONLY* to be used in sensor uid generation. any other caller should use the default "default" version!
    :return: entity id
    """
    # transform array index to be just a suffix
    if channel_id.endswith("]"):
        channel_id = channel_id.replace("[", "_").replace("]", "")

    # concat component and channel id
    s = f"{component_name}_{channel_id}"

    if normalization == "old":
        s = __normalize_for_id_old(s)
    else:
        s = __normalize_for_id(s)

    return f"{kind}.{s}"


def channel_to_translation_key(channel_id: str) -> str:
    """
    Convert a channel_id to a translation key.

    array channels (e.g. "Measurement.DcMs.Watt[0]") share a single translation key for all indices,
    which is suffixed with "_indexed" (e.g. "measurement_dcms_watt_indexed").
    the translated name of these channels is expected to contain an "{index}" placeholder
    (see channel_to_translation_placeholders).
    the suffix ensures that an array channel never shares a translation key with a non-array channel
    of the same name (e.g. "Measurement.Bat.Vol" and "Measurement.Bat.Vol[0]").

    :param channel_id: The channel_id of the channel.
    :return: translation key
    """
    # remove array index
    if channel_id.endswith("]"):
        bracket_start = channel_id.rfind("[")
        return f"{__normalize_for_id(channel_id[0:bracket_start])}_indexed"

    return __normalize_for_id(channel_id)


def channel_to_translation_placeholders(channel_id: str) -> dict[str, str]:
    """
    Get the translation placeholders for a channel_id.

    for array channels, this contains the array index as "index" placeholder
    (e.g. "Measurement.DcMs.Watt[1]" -> {"index": "1"}).

    :param channel_id: The channel_id of the channel.
    :return: translation placeholders, empty for non-array channels
    """
    if channel_id.endswith("]"):
        bracket_start = channel_id.rfind("[")
        return {"index": channel_id[bracket_start + 1 : -1]}

    return {}
