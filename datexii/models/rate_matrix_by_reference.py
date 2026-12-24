from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.rate_matrix_versioned_reference_2 import (
    RateMatrixVersionedReference2,
)
from datexii.models.rates_2 import Rates2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateMatrixByReference(Rates2):
    rate_table_reference: RateMatrixVersionedReference2 = field(
        metadata={
            "name": "rateTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    rate_matrix_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateMatrixByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
