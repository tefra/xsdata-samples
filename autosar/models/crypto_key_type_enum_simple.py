from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class CryptoKeyTypeEnumSimple(StrEnum):
    """
    :cvar PRIVATE_KEY: This denotes a private key.
    :cvar PUBLIC_KEY: This denotes a public key.
    :cvar SYMMETRIC_KEY: This denotes a symmetric key.
    """

    PRIVATE_KEY = "PRIVATE-KEY"
    PUBLIC_KEY = "PUBLIC-KEY"
    SYMMETRIC_KEY = "SYMMETRIC-KEY"
