from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.object_reference_property_type import (
    ObjectReferencePropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdScopeDescriptionType:
    """
    Description of the class of information covered by the information.
    """

    class Meta:
        name = "MD_ScopeDescription_Type"

    choice: list[
        MdScopeDescriptionType.Attributes
        | MdScopeDescriptionType.Features
        | MdScopeDescriptionType.FeatureInstances
        | MdScopeDescriptionType.AttributeInstances
        | MdScopeDescriptionType.Dataset
        | MdScopeDescriptionType.Other
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "attributes",
                    "type": ForwardRef("MdScopeDescriptionType.Attributes"),
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "features",
                    "type": ForwardRef("MdScopeDescriptionType.Features"),
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "featureInstances",
                    "type": ForwardRef(
                        "MdScopeDescriptionType.FeatureInstances"
                    ),
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "attributeInstances",
                    "type": ForwardRef(
                        "MdScopeDescriptionType.AttributeInstances"
                    ),
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "dataset",
                    "type": ForwardRef("MdScopeDescriptionType.Dataset"),
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "other",
                    "type": ForwardRef("MdScopeDescriptionType.Other"),
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class Attributes(ObjectReferencePropertyType):
        pass

    @dataclass(kw_only=True)
    class Features(ObjectReferencePropertyType):
        pass

    @dataclass(kw_only=True)
    class FeatureInstances(ObjectReferencePropertyType):
        pass

    @dataclass(kw_only=True)
    class AttributeInstances(ObjectReferencePropertyType):
        pass

    @dataclass(kw_only=True)
    class Dataset(CharacterStringPropertyType):
        pass

    @dataclass(kw_only=True)
    class Other(CharacterStringPropertyType):
        pass
