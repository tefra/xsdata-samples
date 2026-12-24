from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class PredictionStateEnum(StrEnum):
    NOT_ANNOUNCED = "NOT_ANNOUNCED"
    ANNOUNCED = "ANNOUNCED"
    REALIZED = "REALIZED"
    REVOKED = "REVOKED"


PredictionStateEnum.NOT_ANNOUNCED.__doc__ = (
    "This value is not exposed, it can be present in the database though. It "
    "means that for given platform no playability is or was present or "
    "predicted."
)
PredictionStateEnum.ANNOUNCED.__doc__ = (
    "For given platform no playability is present, but it predicted though, "
    "because it was announced."
)
PredictionStateEnum.REALIZED.__doc__ = (
    "For given platform playability currently is present."
)
PredictionStateEnum.REVOKED.__doc__ = (
    "For given platform playability currently is revoked. It used to be "
    "present though."
)
