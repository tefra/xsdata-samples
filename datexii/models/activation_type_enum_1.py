from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


class ActivationTypeEnum1(StrEnum):
    DYNAMICALLY_ACTIVATED = "dynamicallyActivated"
    PERMANENT = "permanent"
    EXTENDED = "_extended"
