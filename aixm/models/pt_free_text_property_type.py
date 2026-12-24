from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.pt_free_text import PtFreeText

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class PtFreeTextPropertyType(CharacterStringPropertyType):
    class Meta:
        name = "PT_FreeText_PropertyType"

    pt_free_text: PtFreeText | None = field(
        default=None,
        metadata={
            "name": "PT_FreeText",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
