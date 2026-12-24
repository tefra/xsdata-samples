from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassPlace(StrEnum):
    """
    specDomain: V10892 (C-0-D10882-V13922-V10892-cpt).
    """

    PLC = "PLC"
    CITY = "CITY"
    COUNTRY = "COUNTRY"
    COUNTY = "COUNTY"
    PROVINCE = "PROVINCE"
