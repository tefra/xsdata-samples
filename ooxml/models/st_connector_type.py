from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StConnectorType(StrEnum):
    NONE = "none"
    STRAIGHT = "straight"
    ELBOW = "elbow"
    CURVED = "curved"
