from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.derivation_unit_term import DerivationUnitTerm
from aixm.models.unit_definition_type import UnitDefinitionType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class DerivedUnitType(UnitDefinitionType):
    derivation_unit_term: list[DerivationUnitTerm] = field(
        default_factory=list,
        metadata={
            "name": "derivationUnitTerm",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
            "min_occurs": 1,
        },
    )
