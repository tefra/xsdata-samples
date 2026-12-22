from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


class MedicalNeedEnumeration(StrEnum):
    """
    Enumeration of specific Medical USER NEEDs.
    """

    ALLERGIC = "allergic"
    HEART_CONDITION = "heartCondition"
    OTHER_MEDICAL_NEED = "otherMedicalNeed"
