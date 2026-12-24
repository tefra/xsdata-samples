from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class LegalBasis:
    name: MultilingualString = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    version: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 1024,
        },
    )
    date: XmlDate | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    legal_basis_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_legalBasisExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
