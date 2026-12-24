from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class EntityClassNonPersonLivingSubject(StrEnum):
    """
    specDomain: S11621 (C-0-T10882-S13922-S10884-S11621-cpt).
    """

    NLIV = "NLIV"
    ANM = "ANM"
    MIC = "MIC"
    PLNT = "PLNT"
