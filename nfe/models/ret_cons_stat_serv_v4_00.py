from __future__ import annotations

from dataclasses import dataclass

from nfe.models.leiaute_cons_stat_serv_v4_00 import TRetConsStatServ

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class RetConsStatServ(TRetConsStatServ):
    """
    Schema XML de validação do Resultado da Consulta do Status do Serviço.
    """

    class Meta:
        name = "retConsStatServ"
        namespace = "http://www.portalfiscal.inf.br/nfe"
