from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_alg_class import StAlgClass
from ooxml.models.st_alg_type import StAlgType
from ooxml.models.st_crypt_prov import StCryptProv

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtModifyVerifier:
    class Meta:
        name = "CT_ModifyVerifier"

    algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "algorithmName",
            "type": "Attribute",
        },
    )
    hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "hashValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "saltValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    spin_value: int | None = field(
        default=None,
        metadata={
            "name": "spinValue",
            "type": "Attribute",
        },
    )
    crypt_provider_type: StCryptProv | None = field(
        default=None,
        metadata={
            "name": "cryptProviderType",
            "type": "Attribute",
        },
    )
    crypt_algorithm_class: StAlgClass | None = field(
        default=None,
        metadata={
            "name": "cryptAlgorithmClass",
            "type": "Attribute",
        },
    )
    crypt_algorithm_type: StAlgType | None = field(
        default=None,
        metadata={
            "name": "cryptAlgorithmType",
            "type": "Attribute",
        },
    )
    crypt_algorithm_sid: int | None = field(
        default=None,
        metadata={
            "name": "cryptAlgorithmSid",
            "type": "Attribute",
        },
    )
    spin_count: int | None = field(
        default=None,
        metadata={
            "name": "spinCount",
            "type": "Attribute",
        },
    )
    salt_data: bytes | None = field(
        default=None,
        metadata={
            "name": "saltData",
            "type": "Attribute",
            "format": "base64",
        },
    )
    hash_data: bytes | None = field(
        default=None,
        metadata={
            "name": "hashData",
            "type": "Attribute",
            "format": "base64",
        },
    )
    crypt_provider: str | None = field(
        default=None,
        metadata={
            "name": "cryptProvider",
            "type": "Attribute",
        },
    )
    alg_id_ext: int | None = field(
        default=None,
        metadata={
            "name": "algIdExt",
            "type": "Attribute",
        },
    )
    alg_id_ext_source: str | None = field(
        default=None,
        metadata={
            "name": "algIdExtSource",
            "type": "Attribute",
        },
    )
    crypt_provider_type_ext: int | None = field(
        default=None,
        metadata={
            "name": "cryptProviderTypeExt",
            "type": "Attribute",
        },
    )
    crypt_provider_type_ext_source: str | None = field(
        default=None,
        metadata={
            "name": "cryptProviderTypeExtSource",
            "type": "Attribute",
        },
    )
