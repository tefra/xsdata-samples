from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_lock_2 import CtLock2

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Lock(CtLock2):
    class Meta:
        name = "lock"
        namespace = "urn:schemas-microsoft-com:office:office"
