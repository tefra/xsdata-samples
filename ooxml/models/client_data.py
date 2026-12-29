from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_client_data import CtClientData

__NAMESPACE__ = "urn:schemas-microsoft-com:office:excel"


@dataclass(kw_only=True)
class ClientData(CtClientData):
    class Meta:
        namespace = "urn:schemas-microsoft-com:office:excel"
