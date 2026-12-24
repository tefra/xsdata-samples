from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class CommentTypeEnum1(StrEnum):
    ABNORMAL_LOAD_MOVEMENT_NOTE = "abnormalLoadMovementNote"
    DATA_PROCESSING_NOTE = "dataProcessingNote"
    DESCRIPTION = "description"
    INTERNAL_NOTE = "internalNote"
    ROADWORKS_NAME = "roadworksName"
    WARNING = "warning"
    OTHER = "other"
    EXTENDED = "_extended"
