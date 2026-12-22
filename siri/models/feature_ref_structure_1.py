from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.feature_id_ref_structure import FeatureIdRefStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class FeatureRefStructure1:
    """
    Type for reference to a FEATURE.

    :ivar feature_id_ref: Unique identfiier of referenced element, eg
        TOId.
    :ivar feature_type: Type for identifier of FEATURE.
    """

    class Meta:
        name = "FeatureRefStructure"

    feature_id_ref: FeatureIdRefStructure = field(
        metadata={
            "name": "FeatureIdRef",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        }
    )
    feature_type: str | None = field(
        default=None,
        metadata={
            "name": "FeatureType",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
