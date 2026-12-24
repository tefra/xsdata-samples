from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class NutsCodeTypeEnum1(StrEnum):
    NUTS1_CODE = "nuts1Code"
    NUTS2_CODE = "nuts2Code"
    NUTS3_CODE = "nuts3Code"
    LAU1_CODE = "lau1Code"
    LAU2_CODE = "lau2Code"
    EXTENDED = "_extended"
