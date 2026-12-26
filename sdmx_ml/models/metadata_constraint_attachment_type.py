from __future__ import annotations

from dataclasses import dataclass

from sdmx_ml.models.constraint_attachment_type import ConstraintAttachmentType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class MetadataConstraintAttachmentType(ConstraintAttachmentType):
    """
    MetadataConstraintAttachmentType restricts the base
    ConstraintAttachmentType to only allow artefacts related to metadata.
    """
