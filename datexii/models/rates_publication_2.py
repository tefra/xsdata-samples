from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.rate_matrix_2 import RateMatrix2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RatesPublication2(PayloadPublication):
    class Meta:
        name = "RatesPublication"

    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_matrix: list[RateMatrix2] = field(
        default_factory=list,
        metadata={
            "name": "rateMatrix",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "min_occurs": 1,
        },
    )
    rates_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ratesPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
