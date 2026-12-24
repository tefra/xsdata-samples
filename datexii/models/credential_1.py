from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.credential_type_enum_3 import CredentialTypeEnum3
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Credential1:
    class Meta:
        name = "Credential"

    type_value: CredentialTypeEnum3 = field(
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    other_type: str | None = field(
        default=None,
        metadata={
            "name": "otherType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    credential_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_credentialExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
