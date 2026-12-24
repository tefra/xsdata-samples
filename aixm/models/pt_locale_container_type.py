from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.ci_date_property_type import CiDatePropertyType
from aixm.models.ci_responsible_party_property_type import (
    CiResponsiblePartyPropertyType,
)
from aixm.models.localised_character_string_property_type import (
    LocalisedCharacterStringPropertyType,
)
from aixm.models.pt_locale_property_type import PtLocalePropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class PtLocaleContainerType:
    class Meta:
        name = "PT_LocaleContainer_Type"

    description: CharacterStringPropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    locale: PtLocalePropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    date: list[CiDatePropertyType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
            "min_occurs": 1,
        },
    )
    responsible_party: list[CiResponsiblePartyPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "responsibleParty",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
            "min_occurs": 1,
        },
    )
    localised_string: list[LocalisedCharacterStringPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "localisedString",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
            "min_occurs": 1,
        },
    )
