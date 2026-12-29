from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_calendar_type import CtCalendarType
from ooxml.models.ct_lang import CtLang
from ooxml.models.ct_sdt_date_mapping_type import CtSdtDateMappingType
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtDate:
    class Meta:
        name = "CT_SdtDate"

    date_format: CtString2 | None = field(
        default=None,
        metadata={
            "name": "dateFormat",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lid: CtLang | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    store_mapped_data_as: CtSdtDateMappingType | None = field(
        default=None,
        metadata={
            "name": "storeMappedDataAs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    calendar: CtCalendarType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    full_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "fullDate",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
