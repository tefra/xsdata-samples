from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class TravelPreferencesTpaExtensionsOnlineInterlineIndicatorGroupInterlineIndicator:
    """
    Attributes:
        ind: Specifies if the associated data is formatted or not. If
            true, then it is formatted, if false, then not formatted.
    """

    class Meta:
        global_type = False

    ind: bool | None = field(
        default=None,
        metadata={
            "name": "Ind",
            "type": "Attribute",
        },
    )
