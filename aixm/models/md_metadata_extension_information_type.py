from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.ci_online_resource_property_type import (
    CiOnlineResourcePropertyType,
)
from aixm.models.md_extended_element_information_property_type import (
    MdExtendedElementInformationPropertyType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdMetadataExtensionInformationType(AbstractObjectType):
    """
    Information describing metadata extensions.
    """

    class Meta:
        name = "MD_MetadataExtensionInformation_Type"

    extension_on_line_resource: CiOnlineResourcePropertyType | None = field(
        default=None,
        metadata={
            "name": "extensionOnLineResource",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
    extended_element_information: list[
        MdExtendedElementInformationPropertyType
    ] = field(
        default_factory=list,
        metadata={
            "name": "extendedElementInformation",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
        },
    )
