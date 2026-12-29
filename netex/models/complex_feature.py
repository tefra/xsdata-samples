from __future__ import annotations

from dataclasses import dataclass, field

from .complex_feature_version_structure import ComplexFeatureVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ComplexFeature(ComplexFeatureVersionStructure):
    """
    An aggregate of SIMPLE FEATUREs and/or other COMPLEX FEATUREs; e.g. a
    STOP AREA : combination of STOP POINTs ; a train station : combination
    of SIMPLE FEATUREs (POINTs, LINKs) and COMPLEX FEATUREs (STOP AREAs).

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
