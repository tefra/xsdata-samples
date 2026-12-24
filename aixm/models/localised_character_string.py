from __future__ import annotations

from dataclasses import dataclass

from aixm.models.localised_character_string_type import (
    LocalisedCharacterStringType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class LocalisedCharacterString(LocalisedCharacterStringType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gmd"
