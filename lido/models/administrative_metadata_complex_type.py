from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.lang_value import LangValue
from lido.models.record_wrap import RecordWrap
from lido.models.resource_wrap import ResourceWrap
from lido.models.rights_work_wrap import RightsWorkWrap

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class AdministrativeMetadataComplexType:
    """
    Defines the administrative metadata for an object/work record.
    """

    class Meta:
        name = "administrativeMetadataComplexType"

    rights_work_wrap: RightsWorkWrap | None = field(
        default=None,
        metadata={
            "name": "rightsWorkWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    record_wrap: RecordWrap = field(
        metadata={
            "name": "recordWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        }
    )
    resource_wrap: ResourceWrap | None = field(
        default=None,
        metadata={
            "name": "resourceWrap",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    lang: str | LangValue = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        }
    )
