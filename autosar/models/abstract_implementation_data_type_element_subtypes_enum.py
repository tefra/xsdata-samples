from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class AbstractImplementationDataTypeElementSubtypesEnum(StrEnum):
    ABSTRACT_IMPLEMENTATION_DATA_TYPE_ELEMENT = (
        "ABSTRACT-IMPLEMENTATION-DATA-TYPE-ELEMENT"
    )
    CPP_IMPLEMENTATION_DATA_TYPE_ELEMENT = (
        "CPP-IMPLEMENTATION-DATA-TYPE-ELEMENT"
    )
    IMPLEMENTATION_DATA_TYPE_ELEMENT = "IMPLEMENTATION-DATA-TYPE-ELEMENT"
