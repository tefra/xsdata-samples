from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.entity_name_part_type import EntityNamePartType
from cda.models.enxp import Enxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EnGiven(Enxp):
    class Meta:
        name = "en.given"

    part_type: EntityNamePartType = field(
        init=False,
        default=EntityNamePartType.GIV,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
