from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class OperatorActionOriginEnum1(StrEnum):
    EXTERNAL = "external"
    INTERNAL = "internal"
    EXTENDED = "_extended"
