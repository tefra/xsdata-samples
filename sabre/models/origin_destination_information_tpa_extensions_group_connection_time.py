from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupConnectionTime:
    """
    Attributes:
        min:
        max:
        excluded_connection_begin: Excluded connection time begin in
            format HHMM
        excluded_connection_end: Excluded connection time end in format
            HHMM
        enable_excluded_connection: Enable excluded connection time
            (default: true)
    """

    class Meta:
        global_type = False

    min: int | None = field(
        default=None,
        metadata={
            "name": "Min",
            "type": "Attribute",
        },
    )
    max: int | None = field(
        default=None,
        metadata={
            "name": "Max",
            "type": "Attribute",
        },
    )
    excluded_connection_begin: str | None = field(
        default=None,
        metadata={
            "name": "ExcludedConnectionBegin",
            "type": "Attribute",
            "pattern": r"^(?:([0-1][0-9]|2[0-3])[0-5][0-9])$",
        },
    )
    excluded_connection_end: str | None = field(
        default=None,
        metadata={
            "name": "ExcludedConnectionEnd",
            "type": "Attribute",
            "pattern": r"^(?:([0-1][0-9]|2[0-3])[0-5][0-9])$",
        },
    )
    enable_excluded_connection: bool | None = field(
        default=None,
        metadata={
            "name": "EnableExcludedConnection",
            "type": "Attribute",
        },
    )
