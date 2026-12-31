from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.suitability_structure import SuitabilityStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityAccessibilityGroupSuitabilities:
    """
    :ivar suitability: Type of specific need for which the facility is
        appropriate.
    """

    class Meta:
        global_type = False

    suitability: list[SuitabilityStructure] = field(
        default_factory=list,
        metadata={
            "name": "Suitability",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
