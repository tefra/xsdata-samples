from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_alg_class import StAlgClass
from ooxml.models.st_alg_type import StAlgType
from ooxml.models.st_crypt_prov import StCryptProv
from ooxml.models.st_doc_protect import StDocProtect
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocProtect:
    class Meta:
        name = "CT_DocProtect"

    edit: StDocProtect | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    formatting: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    enforcement: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "algorithmName",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "hashValue",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "format": "base64",
        },
    )
    salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "saltValue",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "format": "base64",
        },
    )
    spin_count: int | None = field(
        default=None,
        metadata={
            "name": "spinCount",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_provider_type: StCryptProv | None = field(
        default=None,
        metadata={
            "name": "cryptProviderType",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_algorithm_class: StAlgClass | None = field(
        default=None,
        metadata={
            "name": "cryptAlgorithmClass",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_algorithm_type: StAlgType | None = field(
        default=None,
        metadata={
            "name": "cryptAlgorithmType",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_algorithm_sid: int | None = field(
        default=None,
        metadata={
            "name": "cryptAlgorithmSid",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_spin_count: int | None = field(
        default=None,
        metadata={
            "name": "cryptSpinCount",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_provider: str | None = field(
        default=None,
        metadata={
            "name": "cryptProvider",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    alg_id_ext: bytes | None = field(
        default=None,
        metadata={
            "name": "algIdExt",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    alg_id_ext_source: str | None = field(
        default=None,
        metadata={
            "name": "algIdExtSource",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    crypt_provider_type_ext: bytes | None = field(
        default=None,
        metadata={
            "name": "cryptProviderTypeExt",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 4,
            "format": "base16",
        },
    )
    crypt_provider_type_ext_source: str | None = field(
        default=None,
        metadata={
            "name": "cryptProviderTypeExtSource",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hash: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "format": "base64",
        },
    )
    salt: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "format": "base64",
        },
    )
