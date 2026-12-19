from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_cons_stat_serv_v4_00 import TConsStatServ

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class ConsStatServ(TConsStatServ):
    """
    Schema XML de validação do Pedido de Consulta do Status do Serviço.
    """

    class Meta:
        name = "consStatServ"
        namespace = "http://www.portalfiscal.inf.br/nfe"
