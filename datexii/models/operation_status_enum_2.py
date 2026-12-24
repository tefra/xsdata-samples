from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class OperationStatusEnum2(StrEnum):
    IN_OPERATION = "inOperation"
    LIMITED_OPERATION = "limitedOperation"
    NOT_IN_OPERATION = "notInOperation"
    NOT_IN_OPERATION_ABNORMAL = "notInOperationAbnormal"
    TECHNICAL_DEFECT = "technicalDefect"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"
