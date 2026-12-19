from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_inut_nfe_v4_00 import TProcInutNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class ProcInutNFe(TProcInutNFe):
    """
    Pedido de inutilização de númeração de NF-e processado.
    """

    class Meta:
        namespace = "http://www.portalfiscal.inf.br/nfe"
