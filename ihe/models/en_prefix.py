from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.entity_name_part_type import EntityNamePartType
from ihe.models.enxp import Enxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EnPrefix(Enxp):
    class Meta:
        name = "en.prefix"

    part_type: EntityNamePartType = field(
        init=False,
        default=EntityNamePartType.PFX,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
