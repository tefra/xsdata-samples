from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.requisition_category_6 import RequisitionCategory6
from travelport.models.requisition_type_6 import RequisitionType6

__NAMESPACE__ = "http://www.travelport.com/schema/common_v34_0"


@dataclass(kw_only=True)
class Requisition6:
    """
    Requisition Form of Payment.

    Parameters
    ----------
    number
        Requisition number used for accounting
    category
        Classification Category for the requisition payment
    type_value
        Type can be Cash or Credit for category as Government
    """

    class Meta:
        name = "Requisition"
        namespace = "http://www.travelport.com/schema/common_v34_0"

    number: str | None = field(
        default=None,
        metadata={
            "name": "Number",
            "type": "Attribute",
        },
    )
    category: RequisitionCategory6 | None = field(
        default=None,
        metadata={
            "name": "Category",
            "type": "Attribute",
        },
    )
    type_value: RequisitionType6 | None = field(
        default=None,
        metadata={
            "name": "Type",
            "type": "Attribute",
        },
    )
