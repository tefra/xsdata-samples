from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.ds_association_type_code import DsAssociationTypeCode
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DsAssociationTypeCodePropertyType:
    class Meta:
        name = "DS_AssociationTypeCode_PropertyType"

    ds_association_type_code: DsAssociationTypeCode | None = field(
        default=None,
        metadata={
            "name": "DS_AssociationTypeCode",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gmd",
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
