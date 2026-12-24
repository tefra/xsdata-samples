from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.rate_table_versioned_reference_2 import (
    RateTableVersionedReference2,
)
from datexii.models.rates_2 import Rates2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateTableByReference(Rates2):
    rate_reference: RateTableVersionedReference2 = field(
        metadata={
            "name": "rateReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    rate_table_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateTableByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
