from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDuration

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PermitSubjectToFee:
    amount_due: Decimal | None = field(
        default=None,
        metadata={
            "name": "amountDue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "total_digits": 8,
            "fraction_digits": 2,
        },
    )
    maximum_access_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "maximumAccessDuration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    payment_information: str | None = field(
        default=None,
        metadata={
            "name": "paymentInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_subject_to_fee_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_permitSubjectToFeeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
