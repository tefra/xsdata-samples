from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.rate_matrix_versioned_reference_1 import (
    RateMatrixVersionedReference1,
)
from datexii.models.rate_table_versioned_reference_1 import (
    RateTableVersionedReference1,
)
from datexii.models.rates_1 import Rates1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RatesByReference(Rates1):
    rate_table_reference: RateTableVersionedReference1 = field(
        metadata={
            "name": "rateTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    rate_matrix_reference: RateMatrixVersionedReference1 | None = field(
        default=None,
        metadata={
            "name": "rateMatrixReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rates_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ratesByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
