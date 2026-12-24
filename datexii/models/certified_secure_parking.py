from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class CertifiedSecureParking:
    type_of_certification: MultilingualString = field(
        metadata={
            "name": "typeOfCertification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    date_of_certification: XmlDate = field(
        metadata={
            "name": "dateOfCertification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    certified_secure_parking_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_certifiedSecureParkingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
