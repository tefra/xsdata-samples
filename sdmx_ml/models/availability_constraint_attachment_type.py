from __future__ import annotations

from dataclasses import dataclass

from sdmx_ml.models.constraint_attachment_type import ConstraintAttachmentType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class AvailabilityConstraintAttachmentType(ConstraintAttachmentType):
    """
    AvailabilityConstraintAttachmentType describes a collection of
    references to data-related artefacts, for which availability is
    provided.
    """
