from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.entity_name_part_type import EntityNamePartType
from cda.models.enxp import Enxp

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class EnDelimiter(Enxp):
    class Meta:
        name = "en.delimiter"

    part_type: EntityNamePartType = field(
        init=False,
        default=EntityNamePartType.DEL,
        metadata={
            "name": "partType",
            "type": "Attribute",
        },
    )
