from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassRoot(StrEnum):
    """
    specDomain: S13922 (C-0-T10882-S13922-cpt).
    """

    NLIV = "NLIV"
    ANM = "ANM"
    MIC = "MIC"
    PLNT = "PLNT"
    LIV = "LIV"
    PSN = "PSN"
    CONT = "CONT"
    HOLD = "HOLD"
    DEV = "DEV"
    CER = "CER"
    MODDV = "MODDV"
    MMAT = "MMAT"
    MAT = "MAT"
    CHEM = "CHEM"
    FOOD = "FOOD"
    STATE = "STATE"
    NAT = "NAT"
    ORG = "ORG"
    PUB = "PUB"
    PLC = "PLC"
    CITY = "CITY"
    COUNTRY = "COUNTRY"
    COUNTY = "COUNTY"
    PROVINCE = "PROVINCE"
    ENT = "ENT"
    RGRP = "RGRP"
    HCE = "HCE"
