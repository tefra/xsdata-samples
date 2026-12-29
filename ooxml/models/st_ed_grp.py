from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StEdGrp(StrEnum):
    NONE = "none"
    EVERYONE = "everyone"
    ADMINISTRATORS = "administrators"
    CONTRIBUTORS = "contributors"
    EDITORS = "editors"
    OWNERS = "owners"
    CURRENT = "current"
