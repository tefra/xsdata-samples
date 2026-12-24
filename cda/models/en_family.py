from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.entity_name_part_type import EntityNamePartType
from cda.models.enxp import Enxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EnFamily(Enxp):
    class Meta:
        name = "en.family"

    part_type: EntityNamePartType = field(
        init=False,
        default=EntityNamePartType.FAM,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
