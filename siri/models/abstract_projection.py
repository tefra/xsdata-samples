from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.feature_ref_structure_1 import FeatureRefStructure1

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AbstractProjection:
    """
    :ivar features: GIS Features that this element projects onto.
    """

    features: AbstractProjection.Features | None = field(
        default=None,
        metadata={
            "name": "Features",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )

    @dataclass(kw_only=True)
    class Features:
        """
        :ivar gis_feature_ref: Identifier of FEATURE in a GIS data
            system.
        """

        gis_feature_ref: list[FeatureRefStructure1] = field(
            default_factory=list,
            metadata={
                "name": "GisFeatureRef",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/ifopt",
                "min_occurs": 1,
            },
        )
