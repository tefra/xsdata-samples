from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_service_access_code_ref_structure_type import (
    NameOfClassServiceAccessCodeRefStructureType,
)
from .travel_document_ref_structure import TravelDocumentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceAccessCodeRefStructure(TravelDocumentRefStructure):
    """
    Type for a reference to a SERVICE ACCESS CODE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServiceAccessCodeRefStructure
    """

    name_of_ref_class: NameOfClassServiceAccessCodeRefStructureType = field(
        default=NameOfClassServiceAccessCodeRefStructureType.SERVICE_ACCESS_CODE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
