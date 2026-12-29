from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_names_rel_structure import AlternativeNamesRelStructure
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfConcessionVersionStructure(TypeOfValueVersionStructure):
    """
    Type for TYPE OF CONCESSION.

    Attributes:
        alternative_names: Alternative names for value.
    """

    class Meta:
        name = "TypeOfConcession_VersionStructure"

    alternative_names: AlternativeNamesRelStructure | None = field(
        default=None,
        metadata={
            "name": "alternativeNames",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
