from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


class StFillMethod(StrEnum):
    NONE = "none"
    LINEAR = "linear"
    SIGMA = "sigma"
    ANY = "any"
    LINEAR_SIGMA = "linear sigma"
