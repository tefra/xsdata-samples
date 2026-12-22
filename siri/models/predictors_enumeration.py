from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class PredictorsEnumeration(StrEnum):
    """
    Allowed values for predictors.
    """

    AVMS_ONLY = "avmsOnly"
    ANYONE = "anyone"
