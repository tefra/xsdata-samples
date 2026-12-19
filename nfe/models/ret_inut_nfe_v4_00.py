from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_inut_nfe_v4_00 import TRetInutNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class RetInutNFe(TRetInutNFe):
    """
    Schema XML de validação do retorno do Pedido de Inutilização de
    Numeração da Nota Fiscal Eletrônica.
    """

    class Meta:
        name = "retInutNFe"
        namespace = "http://www.portalfiscal.inf.br/nfe"
