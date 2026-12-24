from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class DdsProtectionKindEnumSimple(StrEnum):
    """
    :cvar ENCRYPT_AND_SIGN: encryption and MAC transformations (in that
        precise order) are applied
    :cvar ENCRYPT_AND_SIGN_WITH_ORIGIN_AUTHENTICATION: similar to
        "EncryptAndSign" but with additional authentication codes
        produced under different secret keys, which prevents receiving
        peers from impersonating a specific sender
    :cvar NONE: no transformation is applied
    :cvar SIGN: Message Authentication Code (MAC) is applied, no
        encryption
    :cvar SIGN_WITH_ORIGIN_AUTHENTICATION: similar to "sign" but with
        additional authentication codes produced under different secret
        keys, which prevents receiving peers from impersonating a
        specific sender
    """

    ENCRYPT_AND_SIGN = "ENCRYPT-AND-SIGN"
    ENCRYPT_AND_SIGN_WITH_ORIGIN_AUTHENTICATION = (
        "ENCRYPT-AND-SIGN-WITH-ORIGIN-AUTHENTICATION"
    )
    NONE = "NONE"
    SIGN = "SIGN"
    SIGN_WITH_ORIGIN_AUTHENTICATION = "SIGN-WITH-ORIGIN-AUTHENTICATION"
