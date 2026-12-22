from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ImageContentEnumeration(StrEnum):
    """
    Values for image content.
    """

    MAP = "map"
    GRAPHIC = "graphic"
    LOGO = "logo"
