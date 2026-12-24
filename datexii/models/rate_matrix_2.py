from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString
from datexii.models.rate_table_2 import RateTable2
from datexii.models.rates_2 import Rates2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RateMatrix2(Rates2):
    class Meta:
        name = "RateMatrix"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_table: list[RateTable2] = field(
        default_factory=list,
        metadata={
            "name": "rateTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "min_occurs": 1,
        },
    )
    rate_matrix_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rateMatrixExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
