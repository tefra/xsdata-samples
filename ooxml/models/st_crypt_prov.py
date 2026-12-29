from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/sharedTypes"
)


class StCryptProv(StrEnum):
    RSA_AES = "rsaAES"
    RSA_FULL = "rsaFull"
    CUSTOM = "custom"
