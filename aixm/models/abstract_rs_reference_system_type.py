from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.ex_extent_property_type import ExExtentPropertyType
from aixm.models.rs_identifier_property_type import RsIdentifierPropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class AbstractRsReferenceSystemType(AbstractObjectType):
    """
    Description of the spatial and temporal reference systems used in the
    dataset.
    """

    class Meta:
        name = "AbstractRS_ReferenceSystem_Type"

    name: RsIdentifierPropertyType = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        }
    )
    domain_of_validity: list[ExExtentPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "domainOfValidity",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
