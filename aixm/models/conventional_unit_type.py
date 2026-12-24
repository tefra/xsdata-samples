from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.conversion_to_preferred_unit import ConversionToPreferredUnit
from aixm.models.derivation_unit_term import DerivationUnitTerm
from aixm.models.rough_conversion_to_preferred_unit import (
    RoughConversionToPreferredUnit,
)
from aixm.models.unit_definition_type import UnitDefinitionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class ConventionalUnitType(UnitDefinitionType):
    conversion_to_preferred_unit_or_rough_conversion_to_preferred_unit: (
        ConversionToPreferredUnit | RoughConversionToPreferredUnit | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "conversionToPreferredUnit",
                    "type": ConversionToPreferredUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "roughConversionToPreferredUnit",
                    "type": RoughConversionToPreferredUnit,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
    derivation_unit_term: list[DerivationUnitTerm] = field(
        default_factory=list,
        metadata={
            "name": "derivationUnitTerm",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
