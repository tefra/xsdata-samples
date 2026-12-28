from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .mac_sec_capability_enum import MacSecCapabilityEnum
from .mac_sec_cipher_suite_config import MacSecCipherSuiteConfig
from .mac_sec_confidentiality_offset_enum import (
    MacSecConfidentialityOffsetEnum,
)
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class MacSecCryptoAlgoConfig:
    """
    This meta-class defines the cryptography configuration for MACsec.

    :ivar capability: This attribute defines the MACsec capability.
    :ivar cipher_suite_configs: Cipher suite configuration to use with
        MACsec.
    :ivar confidentiality_offset: The MACsec confidentiality offset
        specifies the number of bytes starting from the frame header.
        MACsec encrypts only the bytes after the offset in a frame.
    :ivar replay_protection: This attribute is used to configure the
        MACsec replay protection.
    :ivar replay_protection_window: In case replay protection is active,
        this attribute defines the replay protection window.
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "MAC-SEC-CRYPTO-ALGO-CONFIG"

    capability: MacSecCapabilityEnum | None = field(
        default=None,
        metadata={
            "name": "CAPABILITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    cipher_suite_configs: MacSecCryptoAlgoConfig.CipherSuiteConfigs | None = (
        field(
            default=None,
            metadata={
                "name": "CIPHER-SUITE-CONFIGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    confidentiality_offset: MacSecConfidentialityOffsetEnum | None = field(
        default=None,
        metadata={
            "name": "CONFIDENTIALITY-OFFSET",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    replay_protection: Boolean | None = field(
        default=None,
        metadata={
            "name": "REPLAY-PROTECTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    replay_protection_window: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "REPLAY-PROTECTION-WINDOW",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

    @dataclass(kw_only=True)
    class CipherSuiteConfigs:
        mac_sec_cipher_suite_config: list[MacSecCipherSuiteConfig] = field(
            default_factory=list,
            metadata={
                "name": "MAC-SEC-CIPHER-SUITE-CONFIG",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
                "max_occurs": 4,
            },
        )
