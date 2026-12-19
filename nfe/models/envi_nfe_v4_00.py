from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_nfe_v4_00 import TEnviNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class EnviNFe(TEnviNFe):
    """
    Schema XML de validação do Pedido de Concessão de Autorização da Nota
    Fiscal Eletrônica.
    """

    class Meta:
        name = "enviNFe"
        namespace = "http://www.portalfiscal.inf.br/nfe"
