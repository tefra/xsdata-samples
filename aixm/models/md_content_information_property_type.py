from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.md_coverage_description import MdCoverageDescription
from aixm.models.md_feature_catalogue_description import (
    MdFeatureCatalogueDescription,
)
from aixm.models.md_image_description import MdImageDescription
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdContentInformationPropertyType:
    class Meta:
        name = "MD_ContentInformation_PropertyType"

    md_image_description_or_md_coverage_description_or_md_feature_catalogue_description: (
        MdImageDescription
        | MdCoverageDescription
        | MdFeatureCatalogueDescription
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MD_ImageDescription",
                    "type": MdImageDescription,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_CoverageDescription",
                    "type": MdCoverageDescription,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_FeatureCatalogueDescription",
                    "type": MdFeatureCatalogueDescription,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
