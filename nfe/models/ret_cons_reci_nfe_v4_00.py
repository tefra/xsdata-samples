from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_nfe_v4_00 import TRetConsReciNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class RetConsReciNFe(TRetConsReciNFe):
    """
    Schema XML de validação do retorno do Pedido de Consulta do Recido do
    Lote de Notas Fiscais Eletrônicas.
    """

    class Meta:
        name = "retConsReciNFe"
        namespace = "http://www.portalfiscal.inf.br/nfe"
