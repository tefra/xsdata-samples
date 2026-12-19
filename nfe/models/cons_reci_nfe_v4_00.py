from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_nfe_v4_00 import TConsReciNFe

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class ConsReciNFe(TConsReciNFe):
    """
    Schema XML de validação do Pedido de Consulta do Recido do Lote de
    Notas Fiscais Eletrônicas.
    """

    class Meta:
        name = "consReciNFe"
        namespace = "http://www.portalfiscal.inf.br/nfe"
