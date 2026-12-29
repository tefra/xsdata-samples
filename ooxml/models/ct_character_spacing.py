from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_character_spacing import StCharacterSpacing

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtCharacterSpacing:
    class Meta:
        name = "CT_CharacterSpacing"

    val: StCharacterSpacing = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
