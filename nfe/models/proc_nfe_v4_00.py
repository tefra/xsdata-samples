from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_nfe_v4_00 import TNfeProc

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class NfeProc(TNfeProc):
    """
    NF-e processada.
    """

    class Meta:
        name = "nfeProc"
        namespace = "http://www.portalfiscal.inf.br/nfe"
