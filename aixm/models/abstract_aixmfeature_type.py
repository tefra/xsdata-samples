from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmfeature_base_type import (
    AbstractAixmfeatureBaseType,
)
from aixm.models.feature_metadata_property_type import (
    FeatureMetadataPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAixmfeatureType(AbstractAixmfeatureBaseType):
    """
    Adds the FeatureMetadata, which is common to all AIXM features.
    """

    class Meta:
        name = "AbstractAIXMFeatureType"

    feature_metadata: FeatureMetadataPropertyType | None = field(
        default=None,
        metadata={
            "name": "featureMetadata",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )
