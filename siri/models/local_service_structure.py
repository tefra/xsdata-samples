from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_2 import Extensions2
from siri.models.installed_equipment_structure import (
    InstalledEquipmentStructure,
)
from siri.models.service_feature_ref_structure import (
    ServiceFeatureRefStructure,
)
from siri.models.validity_conditions_structure import (
    ValidityConditionsStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class LocalServiceStructure(InstalledEquipmentStructure):
    """
    Type for LOCAL SERVICE.

    :ivar validity_conditions: Condition governing availability of
        serevice.
    :ivar feature_refs: Classification of features.
    :ivar extensions:
    """

    validity_conditions: ValidityConditionsStructure | None = field(
        default=None,
        metadata={
            "name": "ValidityConditions",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    feature_refs: LocalServiceStructure.FeatureRefs | None = field(
        default=None,
        metadata={
            "name": "FeatureRefs",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
    extensions: Extensions2 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )

    @dataclass(kw_only=True)
    class FeatureRefs:
        """
        :ivar feature_ref: Features of LOCAL SERVICE.
        """

        feature_ref: list[ServiceFeatureRefStructure] = field(
            default_factory=list,
            metadata={
                "name": "FeatureRef",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/ifopt",
            },
        )
