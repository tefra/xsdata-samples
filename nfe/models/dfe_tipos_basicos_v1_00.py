from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from xsdata.models.datatype import XmlPeriod

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe"


@dataclass(kw_only=True)
class TALCZFMCBS:
    """
    Tipo Operações em areas incentivadas com CBS Zero.

    :ivar p_aliq_efet_reg_cbs: Percentual efetivo sem a redução

        Alíquota efetiva de referência da CBS aplicável à operação fora
        de áreas ou regimes incentivados.
    :ivar v_trib_reg_cbs: Valor efetivo sem a redução

        Valor da CBS calculado para a operação fora de áreas ou regimes
        incentivado
    """

    p_aliq_efet_reg_cbs: str = field(
        metadata={
            "name": "pAliqEfetRegCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_reg_cbs: str = field(
        metadata={
            "name": "vTribRegCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


class TALCZFMCBSNFetpALCZFMCBS(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"


@dataclass(kw_only=True)
class TAjusteCompet:
    """
    Tipo Ajuste de Competência.

    :ivar compet_apur: Ano e mês referência do período de apuração
        (AAAA-MM)
    :ivar v_ibs: Valor do IBS
    :ivar v_cbs: Valor da CBS
    """

    compet_apur: XmlPeriod = field(
        metadata={
            "name": "competApur",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_inclusive": XmlPeriod("2025-01"),
        }
    )
    v_ibs: str = field(
        metadata={
            "name": "vIBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    v_cbs: str = field(
        metadata={
            "name": "vCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TCredPres:
    """
    Tipo Crédito Presumido.

    :ivar p_cred_pres: Percentual do Crédito Presumido
    :ivar v_cred_pres: Valor do Crédito Presumido
    :ivar v_cred_pres_cond_sus: Valor do Crédito Presumido Condição
        Suspensiva, preencher apenas para cCredPres que possui indicação
        de Condição Suspensiva
    """

    p_cred_pres: str = field(
        metadata={
            "name": "pCredPres",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_cred_pres: str | None = field(
        default=None,
        metadata={
            "name": "vCredPres",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        },
    )
    v_cred_pres_cond_sus: str | None = field(
        default=None,
        metadata={
            "name": "vCredPresCondSus",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        },
    )


@dataclass(kw_only=True)
class TDevTrib:
    """
    Tipo Devolução Tributo.

    :ivar p_dev_trib: Percentual de devolução do tributo, conforme LC
        214/25 art. 118.
    :ivar v_dev_trib: Valor do tributo devolvido ("cashback" de desconto
        na própria Nota Fiscal / Fatura)
    """

    p_dev_trib: str | None = field(
        default=None,
        metadata={
            "name": "pDevTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        },
    )
    v_dev_trib: str = field(
        metadata={
            "name": "vDevTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TDif:
    """
    Tipo Diferimento.

    :ivar p_dif: Percentual do diferimento
    :ivar v_dif: Valor do diferimento
    """

    p_dif: str = field(
        metadata={
            "name": "pDif",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_dif: str = field(
        metadata={
            "name": "vDif",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


class TEnteGov(StrEnum):
    """
    Tipo de Ente Governamental.
    """

    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"
    VALUE_5 = "5"
    VALUE_6 = "6"


@dataclass(kw_only=True)
class TEstornoCred:
    """
    Tipo Estorno de Crédito.

    :ivar v_ibsest_cred: Valor do IBS a ser estornado
    :ivar v_cbsest_cred: Valor da CBS a ser estornada
    """

    v_ibsest_cred: str = field(
        metadata={
            "name": "vIBSEstCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    v_cbsest_cred: str = field(
        metadata={
            "name": "vCBSEstCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TIBSCBSMonoTot:
    """
    Grupo de informações de totais da CBS/IBS com monofasia.

    :ivar v_bcibscbs: Total Base de Calculo
    :ivar g_ibs: Totalização do IBS
    :ivar g_cbs: Totalização da CBS
    :ivar g_mono: Totais da Monofasia

        Só deverá ser utilizado para DFe modelos 55 e 65
    :ivar g_estorno_cred: Totalização do estorno de crédito
    :ivar g_trib_sn: Grupo de totais da composição do valor do IBS e da
        CBS para o Simples Nacional
    """

    v_bcibscbs: str = field(
        metadata={
            "name": "vBCIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    g_ibs: TIBSCBSMonoTot.GIBS | None = field(
        default=None,
        metadata={
            "name": "gIBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cbs: TIBSCBSMonoTot.GCBS | None = field(
        default=None,
        metadata={
            "name": "gCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_mono: TIBSCBSMonoTot.GMono | None = field(
        default=None,
        metadata={
            "name": "gMono",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TIBSCBSMonoTot.GEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_trib_sn: TIBSCBSMonoTot.GTribSN | None = field(
        default=None,
        metadata={
            "name": "gTribSN",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )

    @dataclass(kw_only=True)
    class GIBS:
        """
        :ivar g_ibsuf: Totalização do IBS de competência da UF
        :ivar g_ibsmun: Totalização do IBS de competência Municipal
        :ivar v_ibs: Valor total do IBS
        :ivar v_cred_pres: Total do Crédito Presumido
        :ivar v_cred_pres_cond_sus: Total do Crédito Presumido Condição
            Suspensiva
        """

        g_ibsuf: TIBSCBSMonoTot.GIBS.GIBSUF = field(
            metadata={
                "name": "gIBSUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        g_ibsmun: TIBSCBSMonoTot.GIBS.GIBSMun = field(
            metadata={
                "name": "gIBSMun",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        v_ibs: str = field(
            metadata={
                "name": "vIBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cred_pres: str = field(
            metadata={
                "name": "vCredPres",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cred_pres_cond_sus: str = field(
            metadata={
                "name": "vCredPresCondSus",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

        @dataclass(kw_only=True)
        class GIBSUF:
            """
            :ivar v_dif: Total do Diferimento
            :ivar v_dev_trib: Total de devoluções de tributos
            :ivar v_ibsuf: Valor total do IBS Estadual
            """

            v_dif: str = field(
                metadata={
                    "name": "vDif",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_dev_trib: str = field(
                metadata={
                    "name": "vDevTrib",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_ibsuf: str = field(
                metadata={
                    "name": "vIBSUF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GIBSMun:
            """
            :ivar v_dif: Total do Diferimento
            :ivar v_dev_trib: Total de devoluções de tributos
            :ivar v_ibsmun: Valor total do IBS Municipal
            """

            v_dif: str = field(
                metadata={
                    "name": "vDif",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_dev_trib: str = field(
                metadata={
                    "name": "vDevTrib",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_ibsmun: str = field(
                metadata={
                    "name": "vIBSMun",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

    @dataclass(kw_only=True)
    class GCBS:
        """
        :ivar v_dif: Total do Diferimento
        :ivar v_dev_trib: Total de devoluções de tributos
        :ivar v_cbs: Valor total da CBS
        :ivar v_cred_pres: Total do Crédito Presumido
        :ivar v_cred_pres_cond_sus: Total do Crédito Presumido Condição
            Suspensiva
        """

        v_dif: str = field(
            metadata={
                "name": "vDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_dev_trib: str = field(
            metadata={
                "name": "vDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbs: str = field(
            metadata={
                "name": "vCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cred_pres: str = field(
            metadata={
                "name": "vCredPres",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cred_pres_cond_sus: str = field(
            metadata={
                "name": "vCredPresCondSus",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GMono:
        """
        :ivar v_ibsmono: Valor total do IBS monofásico
        :ivar v_cbsmono: Valor total da CBS monofásica
        :ivar v_ibsmono_reten: Valor total do IBS monofásico sujeito a
            retenção
        :ivar v_cbsmono_reten: Valor total da CBS monofásica sujeita a
            retenção
        :ivar v_ibsmono_ret: Valor do IBS monofásico retido
            anteriormente
        :ivar v_cbsmono_ret: Valor da CBS monofásica retida
            anteriormente
        """

        v_ibsmono: str = field(
            metadata={
                "name": "vIBSMono",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbsmono: str = field(
            metadata={
                "name": "vCBSMono",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_ibsmono_reten: str = field(
            metadata={
                "name": "vIBSMonoReten",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbsmono_reten: str = field(
            metadata={
                "name": "vCBSMonoReten",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_ibsmono_ret: str = field(
            metadata={
                "name": "vIBSMonoRet",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbsmono_ret: str = field(
            metadata={
                "name": "vCBSMonoRet",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GEstornoCred:
        """
        :ivar v_ibsest_cred: Valor total do IBS estornado
        :ivar v_cbsest_cred: Valor total da CBS estornada
        """

        v_ibsest_cred: str = field(
            metadata={
                "name": "vIBSEstCred",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbsest_cred: str = field(
            metadata={
                "name": "vCBSEstCred",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GTribSN:
        """
        :ivar v_ibssn: Valor Total do IBS para os Optantes do Simples
            Nacional
        :ivar v_cbssn: Valor Total da CBS para os Optantes do Simples
            Nacional
        """

        v_ibssn: str = field(
            metadata={
                "name": "vIBSSN",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbssn: str = field(
            metadata={
                "name": "vCBSSN",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )


@dataclass(kw_only=True)
class TIBSCBSTot:
    """
    Grupo de informações de totais da CBS/IBS.

    :ivar v_bcibscbs: Total Base de Calculo
    :ivar g_ibs: Totalização do IBS
    :ivar g_cbs: Totalização da CBS
    :ivar g_estorno_cred: Totalização do estorno de crédito
    """

    v_bcibscbs: str = field(
        metadata={
            "name": "vBCIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    g_ibs: TIBSCBSTot.GIBS = field(
        metadata={
            "name": "gIBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    g_cbs: TIBSCBSTot.GCBS = field(
        metadata={
            "name": "gCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    g_estorno_cred: TIBSCBSTot.GEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )

    @dataclass(kw_only=True)
    class GIBS:
        """
        :ivar g_ibsuf: Totalização do IBS de competência da UF
        :ivar g_ibsmun: Totalização do IBS de competência Municipal
        :ivar v_ibs: Valor total do IBS
        """

        g_ibsuf: TIBSCBSTot.GIBS.GIBSUF = field(
            metadata={
                "name": "gIBSUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        g_ibsmun: TIBSCBSTot.GIBS.GIBSMun = field(
            metadata={
                "name": "gIBSMun",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            }
        )
        v_ibs: str = field(
            metadata={
                "name": "vIBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

        @dataclass(kw_only=True)
        class GIBSUF:
            """
            :ivar v_dif: Total do Diferimento
            :ivar v_dev_trib: Total de devoluções de tributos
            :ivar v_ibsuf: Valor total do IBS Estadual
            """

            v_dif: str = field(
                metadata={
                    "name": "vDif",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_dev_trib: str = field(
                metadata={
                    "name": "vDevTrib",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_ibsuf: str = field(
                metadata={
                    "name": "vIBSUF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GIBSMun:
            """
            :ivar v_dif: Total do Diferimento
            :ivar v_dev_trib: Total de devoluções de tributos
            :ivar v_ibsmun: Valor total do IBS Municipal
            """

            v_dif: str = field(
                metadata={
                    "name": "vDif",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_dev_trib: str = field(
                metadata={
                    "name": "vDevTrib",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_ibsmun: str = field(
                metadata={
                    "name": "vIBSMun",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

    @dataclass(kw_only=True)
    class GCBS:
        """
        :ivar v_dif: Total do Diferimento
        :ivar v_dev_trib: Total de devoluções de tributos
        :ivar v_cbs: Valor total da CBS
        """

        v_dif: str = field(
            metadata={
                "name": "vDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_dev_trib: str = field(
            metadata={
                "name": "vDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbs: str = field(
            metadata={
                "name": "vCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GEstornoCred:
        """
        :ivar v_ibsest_cred: Valor total do IBS estornado
        :ivar v_cbsest_cred: Valor total da CBS estornada
        """

        v_ibsest_cred: str = field(
            metadata={
                "name": "vIBSEstCred",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )
        v_cbsest_cred: str = field(
            metadata={
                "name": "vCBSEstCred",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )


@dataclass(kw_only=True)
class TIS:
    """
    Grupo de informações do Imposto Seletivo.

    :ivar cstis: Código Situação Tributária do Imposto Seletivo
    :ivar c_class_trib_is:
    :ivar v_bcis: Valor do BC
    :ivar p_is: Alíquota do Imposto Seletivo (percentual)
    :ivar ad_rem_is: Alíquota do Imposto Seletivo (por valor)
    :ivar u_trib: Unidade de medida apropriada especificada em Lei
        Ordinaria para fins de apuração do Imposto Seletivo
    :ivar q_trib: Quantidade com abse no campo uTrib informado
    :ivar v_is: Valor do Imposto Seletivo calculado
    """

    cstis: str = field(
        metadata={
            "name": "CSTIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib_is: str = field(
        metadata={
            "name": "cClassTribIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    v_bcis: str | None = field(
        default=None,
        metadata={
            "name": "vBCIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        },
    )
    p_is: str | None = field(
        default=None,
        metadata={
            "name": "pIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        },
    )
    ad_rem_is: str | None = field(
        default=None,
        metadata={
            "name": "adRemIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        },
    )
    u_trib: str | None = field(
        default=None,
        metadata={
            "name": "uTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 1,
            "max_length": 6,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    q_trib: str | None = field(
        default=None,
        metadata={
            "name": "qTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0\.[1-9]{1}[0-9]{3}|0\.[0-9]{3}[1-9]{1}|0\.[0-9]{2}[1-9]{1}[0-9]{1}|0\.[0-9]{1}[1-9]{1}[0-9]{2}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
        },
    )
    v_is: str | None = field(
        default=None,
        metadata={
            "name": "vIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        },
    )


@dataclass(kw_only=True)
class TISTot:
    """
    Grupo de informações de totais do Imposto Seletivo.

    :ivar v_is: Valor Total do Imposto Seletivo
    """

    v_is: str = field(
        metadata={
            "name": "vIS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


class TIndDoacao(StrEnum):
    """
    Tipo Indicador de Doação.
    """

    VALUE_1 = "1"


@dataclass(kw_only=True)
class TMonofasia:
    """
    Grupo de Informações do IBS e CBS em operações com imposto monofásico
    (CST 620).

    :ivar g_ibsmono_ad_rem: Grupo de informações da Tributação
        Monofásica Ad Rem do IBS
    :ivar g_ibsmono_ad_valorem: Grupo de informações da Tributação
        Monofásica Ad Valorem do IBS
    :ivar g_cbsmono_ad_rem: Grupo de informações da Tributação
        Monofásica Ad Rem da CBS
    :ivar g_cbsmono_ad_valorem: Grupo de informações da Tributação
        Monofásica Ad Valorem da CBS
    :ivar v_tot_ibsmono_item: Total de IBS Monofásico.
    :ivar v_tot_cbsmono_item: Total da CBS Monofásica.
    """

    g_ibsmono_ad_rem: TMonofasia.GIBSMonoAdRem | None = field(
        default=None,
        metadata={
            "name": "gIBSMonoAdRem",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibsmono_ad_valorem: TMonofasia.GIBSMonoAdValorem | None = field(
        default=None,
        metadata={
            "name": "gIBSMonoAdValorem",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cbsmono_ad_rem: TMonofasia.GCBSMonoAdRem | None = field(
        default=None,
        metadata={
            "name": "gCBSMonoAdRem",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cbsmono_ad_valorem: TMonofasia.GCBSMonoAdValorem | None = field(
        default=None,
        metadata={
            "name": "gCBSMonoAdValorem",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    v_tot_ibsmono_item: str = field(
        metadata={
            "name": "vTotIBSMonoItem",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    v_tot_cbsmono_item: str = field(
        metadata={
            "name": "vTotCBSMonoItem",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )

    @dataclass(kw_only=True)
    class GIBSMonoAdRem:
        """
        :ivar g_mono_padrao: Grupo de informações da Tributação
            Monofásica Padrão
        :ivar g_mono_reten: Grupo de informações da Tributação
            Monofásica Sujeita à Retenção
        :ivar g_mono_ret: Grupo de informações da Tributação Monofásica
            Retida Anteriormente
        :ivar gp_bio_diferenca: Grupo de informações sobre mistura de
            EAC com gasolina A em percentual inferior ou superior ao
            obrigatório
        """

        g_mono_padrao: TMonofasia.GIBSMonoAdRem.GMonoPadrao | None = field(
            default=None,
            metadata={
                "name": "gMonoPadrao",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_reten: TMonofasia.GIBSMonoAdRem.GMonoReten | None = field(
            default=None,
            metadata={
                "name": "gMonoReten",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_ret: TMonofasia.GIBSMonoAdRem.GMonoRet | None = field(
            default=None,
            metadata={
                "name": "gMonoRet",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        gp_bio_diferenca: TMonofasia.GIBSMonoAdRem.GpBioDiferenca | None = (
            field(
                default=None,
                metadata={
                    "name": "gpBioDiferenca",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
        )

        @dataclass(kw_only=True)
        class GMonoPadrao:
            """
            :ivar q_bcmono: Quantidade tributada na monofasia
            :ivar ad_rem_ibs: Alíquota ad rem do IBS
            :ivar v_ibsmono: Valor do IBS monofásico
            """

            q_bcmono: str = field(
                metadata={
                    "name": "qBCMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            ad_rem_ibs: str = field(
                metadata={
                    "name": "adRemIBS",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_ibsmono: str = field(
                metadata={
                    "name": "vIBSMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoReten:
            """
            :ivar q_bcmono_reten: Quantidade tributada sujeita à
                retenção na monofasia
            :ivar ad_rem_ibsreten: Alíquota ad rem do IBS sujeito à
                retenção
            :ivar v_ibsmono_reten: Valor do IBS monofásico sujeito à
                retenção
            """

            q_bcmono_reten: str = field(
                metadata={
                    "name": "qBCMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            ad_rem_ibsreten: str = field(
                metadata={
                    "name": "adRemIBSReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_ibsmono_reten: str = field(
                metadata={
                    "name": "vIBSMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoRet:
            """
            :ivar v_ibsmono_ret: Valor do IBS retido anteriormente
            """

            v_ibsmono_ret: str = field(
                metadata={
                    "name": "vIBSMonoRet",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GpBioDiferenca:
            """
            :ivar q_bcbio_comb: Quantidade de Biocombustível (EAC) a
                recolher ou a ressarcir
            :ivar v_ibsdiferenca: Valor do IBS correspondente a
                diferença em relação ao pBioObrigatorio
            """

            q_bcbio_comb: str = field(
                metadata={
                    "name": "qBCBioComb",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            v_ibsdiferenca: str = field(
                metadata={
                    "name": "vIBSDiferenca",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

    @dataclass(kw_only=True)
    class GIBSMonoAdValorem:
        """
        :ivar g_mono_padrao: Grupo de informações da Tributação
            Monofásica Padrão
        :ivar g_mono_reten: Grupo de informações da Tributação
            Monofásica Sujeita à Retenção
        :ivar g_mono_ret: Grupo de informações da Tributação Monofásica
            Retida Anteriormente
        :ivar gp_bio_diferenca: Grupo de informações sobre mistura de
            EAC com gasolina A em percentual inferior ou superior ao
            obrigatório
        """

        g_mono_padrao: TMonofasia.GIBSMonoAdValorem.GMonoPadrao | None = field(
            default=None,
            metadata={
                "name": "gMonoPadrao",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_reten: TMonofasia.GIBSMonoAdValorem.GMonoReten | None = field(
            default=None,
            metadata={
                "name": "gMonoReten",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_ret: TMonofasia.GIBSMonoAdValorem.GMonoRet | None = field(
            default=None,
            metadata={
                "name": "gMonoRet",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        gp_bio_diferenca: (
            TMonofasia.GIBSMonoAdValorem.GpBioDiferenca | None
        ) = field(
            default=None,
            metadata={
                "name": "gpBioDiferenca",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )

        @dataclass(kw_only=True)
        class GMonoPadrao:
            """
            :ivar v_bcmono: Valor tributado na monofasia
            :ivar p_aliq_mono_uf: Alíquota ad valorem do IBS Estadual
            :ivar v_ibsmono_uf: Valor do IBS monofásico Estadual
            :ivar p_aliq_mono_mun: Alíquota ad valorem do IBS Municipal
            :ivar v_ibsmono_mun: Valor do IBS monofásico do Municipal
            :ivar v_ibsmono: Valor do IBS monofásico
            """

            v_bcmono: str = field(
                metadata={
                    "name": "vBCMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            p_aliq_mono_uf: str = field(
                metadata={
                    "name": "pAliqMonoUF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_ibsmono_uf: str = field(
                metadata={
                    "name": "vIBSMonoUF",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            p_aliq_mono_mun: str = field(
                metadata={
                    "name": "pAliqMonoMun",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_ibsmono_mun: str = field(
                metadata={
                    "name": "vIBSMonoMun",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            v_ibsmono: str = field(
                metadata={
                    "name": "vIBSMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoReten:
            """
            :ivar v_bcmono_reten: Valor tributado sujeito à retenção na
                monofasia
            :ivar p_aliq_mono_reten: Alíquota ad valorem do IBS sujeito
                à retenção
            :ivar v_ibsmono_reten: Valor do IBS monofásico sujeito à
                retenção
            """

            v_bcmono_reten: str = field(
                metadata={
                    "name": "vBCMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            p_aliq_mono_reten: str = field(
                metadata={
                    "name": "pAliqMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_ibsmono_reten: str = field(
                metadata={
                    "name": "vIBSMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoRet:
            """
            :ivar v_ibsmono_ret: Valor do IBS retido anteriormente
            """

            v_ibsmono_ret: str = field(
                metadata={
                    "name": "vIBSMonoRet",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GpBioDiferenca:
            q_bcbio_comb: str = field(
                metadata={
                    "name": "qBCBioComb",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            v_ibsdiferenca: str = field(
                metadata={
                    "name": "vIBSDiferenca",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

    @dataclass(kw_only=True)
    class GCBSMonoAdRem:
        """
        :ivar g_mono_padrao: Grupo de informações da Tributação
            Monofásica Padrão
        :ivar g_mono_reten: Grupo de informações da Tributação
            Monofásica Sujeita à Retenção
        :ivar g_mono_ret: Grupo de informações da Tributação Monofásica
            Retida Anteriormente
        :ivar gp_bio_diferenca: Grupo de informações sobre mistura de
            EAC com gasolina A em percentual inferior ou superior ao
            obrigatório
        """

        g_mono_padrao: TMonofasia.GCBSMonoAdRem.GMonoPadrao | None = field(
            default=None,
            metadata={
                "name": "gMonoPadrao",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_reten: TMonofasia.GCBSMonoAdRem.GMonoReten | None = field(
            default=None,
            metadata={
                "name": "gMonoReten",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_ret: TMonofasia.GCBSMonoAdRem.GMonoRet | None = field(
            default=None,
            metadata={
                "name": "gMonoRet",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        gp_bio_diferenca: TMonofasia.GCBSMonoAdRem.GpBioDiferenca | None = (
            field(
                default=None,
                metadata={
                    "name": "gpBioDiferenca",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                },
            )
        )

        @dataclass(kw_only=True)
        class GMonoPadrao:
            """
            :ivar q_bcmono: Quantidade tributada na monofasia
            :ivar ad_rem_cbs: Alíquota ad rem da CBS
            :ivar v_cbsmono: Valor da CBS monofásica
            """

            q_bcmono: str = field(
                metadata={
                    "name": "qBCMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            ad_rem_cbs: str = field(
                metadata={
                    "name": "adRemCBS",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_cbsmono: str = field(
                metadata={
                    "name": "vCBSMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoReten:
            """
            :ivar q_bcmono_reten: Quantidade tributada sujeita à
                retenção na monofasia
            :ivar ad_rem_cbsreten: Alíquota ad rem da CBS sujeita à
                retenção
            :ivar v_cbsmono_reten: Valor da CBS monofásica sujeita à
                retenção
            """

            q_bcmono_reten: str = field(
                metadata={
                    "name": "qBCMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            ad_rem_cbsreten: str = field(
                metadata={
                    "name": "adRemCBSReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_cbsmono_reten: str = field(
                metadata={
                    "name": "vCBSMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoRet:
            """
            :ivar v_cbsmono_ret: Valor da CBS retida anteriormente
            """

            v_cbsmono_ret: str = field(
                metadata={
                    "name": "vCBSMonoRet",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GpBioDiferenca:
            """
            :ivar q_bcbio_comb: Quantidade de Biocombustível (EAC) a
                recolher ou a ressarcir
            :ivar v_cbsdiferenca: Valor da CBS correspondente a
                diferença em relação ao pBioObrigatorio
            """

            q_bcbio_comb: str = field(
                metadata={
                    "name": "qBCBioComb",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            v_cbsdiferenca: str = field(
                metadata={
                    "name": "vCBSDiferenca",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

    @dataclass(kw_only=True)
    class GCBSMonoAdValorem:
        """
        :ivar g_mono_padrao: Grupo de informações da Tributação
            Monofásica Padrão
        :ivar g_mono_reten: Grupo de informações da Tributação
            Monofásica Sujeita à Retenção
        :ivar g_mono_ret: Grupo de informações da Tributação Monofásica
            Retida Anteriormente
        :ivar gp_bio_diferenca: Grupo de informações sobre mistura de
            EAC com gasolina A em percentual inferior ou superior ao
            obrigatório
        """

        g_mono_padrao: TMonofasia.GCBSMonoAdValorem.GMonoPadrao | None = field(
            default=None,
            metadata={
                "name": "gMonoPadrao",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_reten: TMonofasia.GCBSMonoAdValorem.GMonoReten | None = field(
            default=None,
            metadata={
                "name": "gMonoReten",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_mono_ret: TMonofasia.GCBSMonoAdValorem.GMonoRet | None = field(
            default=None,
            metadata={
                "name": "gMonoRet",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        gp_bio_diferenca: (
            TMonofasia.GCBSMonoAdValorem.GpBioDiferenca | None
        ) = field(
            default=None,
            metadata={
                "name": "gpBioDiferenca",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )

        @dataclass(kw_only=True)
        class GMonoPadrao:
            """
            :ivar v_bcmono: Valor tributado na monofasia
            :ivar p_aliq_mono_cbs: Alíquota ad valorem da CBS
            :ivar v_cbsmono: Valor da CBS monofásica
            """

            v_bcmono: str = field(
                metadata={
                    "name": "vBCMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            p_aliq_mono_cbs: str = field(
                metadata={
                    "name": "pAliqMonoCBS",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_cbsmono: str = field(
                metadata={
                    "name": "vCBSMono",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoReten:
            """
            :ivar v_bcmono_reten: Valor tributado sujeito à retenção na
                monofasia
            :ivar p_aliq_mono_reten: Alíquota ad valorem da CBS sujeita
                à retenção
            :ivar v_cbsmono_reten: Valor da CBS monofásica sujeita à
                retenção
            """

            v_bcmono_reten: str = field(
                metadata={
                    "name": "vBCMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )
            p_aliq_mono_reten: str = field(
                metadata={
                    "name": "pAliqMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
                }
            )
            v_cbsmono_reten: str = field(
                metadata={
                    "name": "vCBSMonoReten",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GMonoRet:
            """
            :ivar v_cbsmono_ret: Valor da CBS retida anteriormente
            """

            v_cbsmono_ret: str = field(
                metadata={
                    "name": "vCBSMonoRet",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )

        @dataclass(kw_only=True)
        class GpBioDiferenca:
            q_bcbio_comb: str = field(
                metadata={
                    "name": "qBCBioComb",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{4}|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})?)$",
                }
            )
            v_cbsdiferenca: str = field(
                metadata={
                    "name": "vCBSDiferenca",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/nfe",
                    "white_space": "preserve",
                    "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
                }
            )


class TOperCompraGov(StrEnum):
    """
    Tipo da Operação com Ente Governamental.
    """

    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"


@dataclass(kw_only=True)
class TPagRef:
    """
    Tipo Pagamento que ocorre em DFe emitdo anteriormente

    Informado para abater as parcelas de antecipação de pagamento, conforme
    art. 10 §4.

    :ivar ref_dfe: Chave de acesso do documento fiscal de antecipação de
        pagamento

        Obs: esse DFe deverá ter o indAntecipacaoPgto marcado no grupo
        ide
    """

    ref_dfe: list[str] = field(
        default_factory=list,
        metadata={
            "name": "refDFe",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_occurs": 1,
            "max_occurs": 99,
            "max_length": 44,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6}[A-Z0-9]{12}[0-9]{26})$",
        },
    )


@dataclass(kw_only=True)
class TPgtoVinc:
    """
    Tipo Informações da Vinculação com a Transação de Pagamento.
    """

    g_pgto: list[TPgtoVinc.GPgto] = field(
        default_factory=list,
        metadata={
            "name": "gPgto",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_occurs": 1,
            "max_occurs": 99,
        },
    )

    @dataclass(kw_only=True)
    class GPgto:
        """
        :ivar tp_meio_pgto: Código do meio de pagamento (ver IT DFe
            2026.001)
        :ivar cnpjreceb: CNPJ do recebedor do pagamento

            Informar zeros não significativos
        :ivar cnpjbase_psp: CNPJ base da instituição financeira ou de
            pagamento

            Informar zeros não significativos
        :ivar n_pag: Número sequencial do pagamento
        :ivar id_transacao: Identificador da transação financeira, de
            acordo com a transação de pagamento
        """

        tp_meio_pgto: str = field(
            metadata={
                "name": "tpMeioPgto",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[0-9]{2})$",
            }
        )
        cnpjreceb: str = field(
            metadata={
                "name": "CNPJReceb",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[A-Z0-9]{12}[0-9]{2})$",
            }
        )
        cnpjbase_psp: str = field(
            metadata={
                "name": "CNPJBasePSP",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:[A-Z0-9]{8})$",
            }
        )
        n_pag: str = field(
            metadata={
                "name": "nPag",
                "type": "Attribute",
                "white_space": "preserve",
                "pattern": r"^(?:[1-9]{1}[0-9]{0,1}|[1-8]{1}[0-9]{2}|[9]{1}[0-8]{1}[0-9]{1}|[9]{1}[9]{1}[0]{1})$",
            }
        )
        id_transacao: str = field(
            metadata={
                "name": "idTransacao",
                "type": "Attribute",
                "min_length": 2,
                "max_length": 35,
                "white_space": "preserve",
                "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
            }
        )


@dataclass(kw_only=True)
class TRed:
    """
    Tipo Redução Base de Cálculo.

    :ivar p_red_aliq: Percentual de redução de aliquota do cClassTrib
    :ivar p_aliq_efet: Aliquota Efetiva que será aplicada a Base de
        Calculo (em percentual)
    """

    p_red_aliq: str = field(
        metadata={
            "name": "pRedAliq",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    p_aliq_efet: str = field(
        metadata={
            "name": "pAliqEfet",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )


class TTpCredPresIBSZFM(StrEnum):
    """
    Tipo de classificação do Crédito Presumido IBS ZFM.
    """

    VALUE_0 = "0"
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"
    VALUE_4 = "4"


@dataclass(kw_only=True)
class TTransfCred:
    """
    Tipo Transferência de Crédito.

    :ivar v_ibs: Valor do IBS a ser transferido
    :ivar v_cbs: Valor da CBS a ser transferida
    """

    v_ibs: str = field(
        metadata={
            "name": "vIBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    v_cbs: str = field(
        metadata={
            "name": "vCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TTribCompraGov:
    """
    Tipo Tributação Compra Governamental.

    :ivar p_aliq_ibsuf:
    :ivar v_trib_ibsuf: Valor que seria devido a UF, sem aplicação do
        Art. 473. da LC 214/2025
    :ivar p_aliq_ibsmun:
    :ivar v_trib_ibsmun: Valor que seria devido ao município, sem
        aplicação do Art. 473. da LC 214/2025
    :ivar p_aliq_cbs:
    :ivar v_trib_cbs: Valor que seria devido a CBS, sem aplicação do
        Art. 473. da LC 214/2025
    """

    p_aliq_ibsuf: str = field(
        metadata={
            "name": "pAliqIBSUF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_ibsuf: str = field(
        metadata={
            "name": "vTribIBSUF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    p_aliq_ibsmun: str = field(
        metadata={
            "name": "pAliqIBSMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_ibsmun: str = field(
        metadata={
            "name": "vTribIBSMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    p_aliq_cbs: str = field(
        metadata={
            "name": "pAliqCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_cbs: str = field(
        metadata={
            "name": "vTribCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TTribRegular:
    """
    Tipo Tributação Regular.

    :ivar cstreg: Código da Situação Tributária do IBS e CBS

        Informar qual seria o CST caso não cumprida a condição
        resolutória/suspensiva
    :ivar c_class_trib_reg: Informar qual seria o cClassTrib caso não
        cumprida a condição resolutória/suspensiva
    :ivar p_aliq_efet_reg_ibsuf: Alíquota do IBS da UF

        Informar como seria a Alíquota caso não cumprida a condição
        resolutória/suspensiva
    :ivar v_trib_reg_ibsuf: Valor do IBS da UF

        Informar como seria o valor do Tributo caso não cumprida a
        condição resolutória/suspensiva
    :ivar p_aliq_efet_reg_ibsmun: Alíquota do IBS do Município

        Informar como seria a Alíquota caso não cumprida a condição
        resolutória/suspensiva
    :ivar v_trib_reg_ibsmun: Valor do IBS do Município

        Informar como seria o valor do Tributo caso não cumprida a
        condição resolutória/suspensiva
    :ivar p_aliq_efet_reg_cbs: Alíquota da CBS

        Informar como seria a Alíquota caso não cumprida a condição
        resolutória/suspensiva
    :ivar v_trib_reg_cbs: Valor da CBS

        Informar como seria o valor do Tributo caso não cumprida a
        condição resolutória/suspensiva
    """

    cstreg: str = field(
        metadata={
            "name": "CSTReg",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib_reg: str = field(
        metadata={
            "name": "cClassTribReg",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    p_aliq_efet_reg_ibsuf: str = field(
        metadata={
            "name": "pAliqEfetRegIBSUF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_reg_ibsuf: str = field(
        metadata={
            "name": "vTribRegIBSUF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    p_aliq_efet_reg_ibsmun: str = field(
        metadata={
            "name": "pAliqEfetRegIBSMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_reg_ibsmun: str = field(
        metadata={
            "name": "vTribRegIBSMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    p_aliq_efet_reg_cbs: str = field(
        metadata={
            "name": "pAliqEfetRegCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_reg_cbs: str = field(
        metadata={
            "name": "vTribRegCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TTribSN:
    """
    Tipo Detalhamento dos Tributos por Item.

    :ivar g_ibssn: Grupo de informações da composição do valor do IBS
        para o Simples Nacional
    :ivar g_cbssn: Grupo de informações da composição do valor da CBS
        para o Simples Nacional
    """

    g_ibssn: TTribSN.GIBSSN | None = field(
        default=None,
        metadata={
            "name": "gIBSSN",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cbssn: TTribSN.GCBSSN = field(
        metadata={
            "name": "gCBSSN",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )

    @dataclass(kw_only=True)
    class GIBSSN:
        """
        :ivar p_ibssn: Alíquota efetiva do IBS para os Optantes do
            Simples
        :ivar v_ibssn: Valor do IBS para os Optantes do Simples Nacional
        """

        p_ibssn: str = field(
            metadata={
                "name": "pIBSSN",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        v_ibssn: str = field(
            metadata={
                "name": "vIBSSN",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GCBSSN:
        """
        :ivar p_cbssn: Alíquota efetiva da CBS para os Optantes do
            Simples
        :ivar v_cbssn: Valor da CBS para os Optantes do Simples Nacional
        """

        p_cbssn: str = field(
            metadata={
                "name": "pCBSSN",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        v_cbssn: str = field(
            metadata={
                "name": "vCBSSN",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )


@dataclass(kw_only=True)
class TALCZFMCBSNFe:
    """
    Tipo Operações em áreas incentivadas (ALC/ZFM) - CBS (alíquota zero).

    :ivar tp_alczfmcbs: Tipo de aplicação da alíquota zero da CBS.
    :ivar n_proc_suframa: Número do processo na Suframa para o item
        comercializado.
    :ivar p_aliq_efet_reg_cbs: Percentual efetivo sem a redução

        Alíquota efetiva de referência da CBS aplicável à operação fora
        de áreas ou regimes incentivados.
    :ivar v_trib_reg_cbs: Valor efetivo sem a redução

        Valor da CBS calculado para a operação fora de áreas ou regimes
        incentivado
    """

    class Meta:
        name = "TALCZFMCBS_NFe"

    tp_alczfmcbs: TALCZFMCBSNFetpALCZFMCBS = field(
        metadata={
            "name": "tpALCZFMCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
        }
    )
    n_proc_suframa: str | None = field(
        default=None,
        metadata={
            "name": "nProcSuframa",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_length": 8,
            "max_length": 12,
            "white_space": "preserve",
            "pattern": r"^(?:[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}|[!-ÿ]{1})$",
        },
    )
    p_aliq_efet_reg_cbs: str = field(
        metadata={
            "name": "pAliqEfetRegCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    v_trib_reg_cbs: str = field(
        metadata={
            "name": "vTribRegCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TCIBS:
    """
    Tipo CBS IBS Completo.

    :ivar v_bc: Valor do BC
    :ivar g_ibsuf: Grupo de informações do IBS na UF
    :ivar g_ibsmun: Grupo de Informações do IBS no Município
    :ivar v_ibs: Valor do IBS
    :ivar g_cbs: Grupo de Tributação da CBS
    :ivar g_trib_regular: Grupo de informações da Tributação Regular.
        Informar como seria a tributação caso não cumprida a condição
        resolutória/suspensiva. Exemplo 1: Art. 442, §4. Operações com
        ZFM e ALC. Exemplo 2: Operações com suspensão do tributo.
    :ivar g_trib_compra_gov: Grupo de informações da composição do valor
        do IBS e da CBS em compras governamental
    """

    v_bc: str = field(
        metadata={
            "name": "vBC",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    g_ibsuf: TCIBS.GIBSUF = field(
        metadata={
            "name": "gIBSUF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    g_ibsmun: TCIBS.GIBSMun = field(
        metadata={
            "name": "gIBSMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    v_ibs: str = field(
        metadata={
            "name": "vIBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    g_cbs: TCIBS.GCBS = field(
        metadata={
            "name": "gCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    g_trib_regular: TTribRegular | None = field(
        default=None,
        metadata={
            "name": "gTribRegular",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_trib_compra_gov: TTribCompraGov | None = field(
        default=None,
        metadata={
            "name": "gTribCompraGov",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )

    @dataclass(kw_only=True)
    class GCBS:
        """
        :ivar p_cbs: Aliquota da CBS (em percentual)
        :ivar g_dif: Grupo de campos do Diferimento
        :ivar g_dev_trib: Grupo de Informações da devolução de tributos
        :ivar g_red: Grupo de campos da redução de aliquota
        :ivar g_alczfmcbs: Grupo de operações em áreas incentivadas
            (ALC/ZFM) - CBS (alíquota zero)

            Grupo de informações para identificação de operações em
            áreas incentivadas (ALC/ZFM) com alíquota zero da CBS,
            conforme arts. 451 e 466 da LC 214/2025, quando fornecedor e
            destinatário estiverem nessas áreas, distinguindo a
            existência de processo aprovado na Suframa.
        :ivar v_cbs: Valor da CBS
        """

        p_cbs: str = field(
            metadata={
                "name": "pCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        g_dif: TDif | None = field(
            default=None,
            metadata={
                "name": "gDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_dev_trib: TDevTrib | None = field(
            default=None,
            metadata={
                "name": "gDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_red: TRed | None = field(
            default=None,
            metadata={
                "name": "gRed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_alczfmcbs: TALCZFMCBS | None = field(
            default=None,
            metadata={
                "name": "gALCZFMCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        v_cbs: str = field(
            metadata={
                "name": "vCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GIBSUF:
        """
        :ivar p_ibsuf: Aliquota do IBS de competência das UF (em
            percentual)
        :ivar g_dif: Grupo de campos do Diferimento
        :ivar g_dev_trib: Grupo de Informações da devolução de tributos
        :ivar g_red: Grupo de campos da redução de aliquota
        :ivar v_ibsuf: Valor do IBS de competência das UF
        """

        p_ibsuf: str = field(
            metadata={
                "name": "pIBSUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        g_dif: TDif | None = field(
            default=None,
            metadata={
                "name": "gDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_dev_trib: TDevTrib | None = field(
            default=None,
            metadata={
                "name": "gDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_red: TRed | None = field(
            default=None,
            metadata={
                "name": "gRed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        v_ibsuf: str = field(
            metadata={
                "name": "vIBSUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GIBSMun:
        """
        :ivar p_ibsmun: Aliquota do IBS Municipal (em percentual)
        :ivar g_dif: Grupo de campos do Diferimento
        :ivar g_dev_trib: Grupo de Informações da devolução de tributos
        :ivar g_red: Grupo de campos da redução de aliquota
        :ivar v_ibsmun: Valor do IBS Municipal
        """

        p_ibsmun: str = field(
            metadata={
                "name": "pIBSMun",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        g_dif: TDif | None = field(
            default=None,
            metadata={
                "name": "gDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_dev_trib: TDevTrib | None = field(
            default=None,
            metadata={
                "name": "gDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_red: TRed | None = field(
            default=None,
            metadata={
                "name": "gRed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        v_ibsmun: str = field(
            metadata={
                "name": "vIBSMun",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )


@dataclass(kw_only=True)
class TCompraGov:
    """
    Tipo Compras Governamentais

    Cada DFe que utilizar deverá utilizar esses tipo no grupo ide.

    :ivar tp_ente_gov: Para administração pública direta e suas
        autarquias e fundações: 1=União 2=Estados 3=Distrito Federal
        4=Municípios 5=Consórcio Público 6=Comitê Gestor do IBS
    :ivar p_redutor: Percentual de redução de alíquota em compra
        governamental
    :ivar tp_oper_gov: Tipo da operação com ente governamental: 1 –
        Fornecimento com pagamento posterior; 2 - Recebimento do
        pagamento com fornecimento já realizado; 3 – Fornecimento com
        pagamento já realizado; 4 – Recebimento do pagamento com
        fornecimento posterior;
    :ivar ref_dfe_ant: Chave de acesso do documento fiscal anterior.

        Deverá ser informado para tpOperGov 2 e 3 e vedado para os tipos
        1 e 4.

        No caso do tpOperGov 2 aceitará apenas uma chave referenciada,
        no tipo 3 poderá aceitar múltiplas chaves

        Obs: a chave de acesso deverá ser de um emitente com o mesmo
        CNPJ base
    """

    tp_ente_gov: TEnteGov = field(
        metadata={
            "name": "tpEnteGov",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    p_redutor: str = field(
        metadata={
            "name": "pRedutor",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    tp_oper_gov: TOperCompraGov = field(
        metadata={
            "name": "tpOperGov",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    ref_dfe_ant: list[str] = field(
        default_factory=list,
        metadata={
            "name": "refDFeAnt",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_occurs": 99,
            "max_length": 44,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6}[A-Z0-9]{12}[0-9]{26})$",
        },
    )


@dataclass(kw_only=True)
class TCompraGovReduzido:
    """
    Tipo Compras Governamentais

    Cada DFe que utilizar deverá utilizar esses tipo no grupo ide.

    :ivar tp_ente_gov: Para administração pública direta e suas
        autarquias e fundações: 1=União 2=Estados 3=Distrito Federal
        4=Municípios 5=Consórcio Público 6=Comitê Gestor do IBS
    :ivar p_redutor: Percentual de redução de aliquota em compra
        governamental
    :ivar tp_oper_gov: Tipo da operação com ente governamental: 1 –
        Fornecimento com pagamento posterior;

        2 - Recebimento do pagamento com fornecimento já realizado;

        3 – Fornecimento com pagamento já realizado;

        4 – Recebimento do pagamento com fornecimento posterior;
    :ivar ref_dfe_ant: Chave de acesso do documento fiscal anterior.

        Deverá ser informado para tpOperGov 2 e 3 e vedado para os tipos
        1 e 4.

        No caso do tpOperGov 2 aceitará apenas uma chave referenciada,
        no tipo 3 poderá aceitar múltiplas chaves

        Obs: a chave de acesso deverá ser de um emitente com o mesmo
        CNPJ base
    """

    tp_ente_gov: TEnteGov = field(
        metadata={
            "name": "tpEnteGov",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    p_redutor: str = field(
        metadata={
            "name": "pRedutor",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
        }
    )
    tp_oper_gov: TOperCompraGov = field(
        metadata={
            "name": "tpOperGov",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    ref_dfe_ant: list[str] = field(
        default_factory=list,
        metadata={
            "name": "refDFeAnt",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "max_occurs": 99,
            "max_length": 44,
            "white_space": "preserve",
            "pattern": r"^(?:[0-9]{6}[A-Z0-9]{12}[0-9]{26})$",
        },
    )


@dataclass(kw_only=True)
class TCredPresIBSZFM:
    """
    Tipo Informações do crédito presumido de IBS para fornecimentos a
    partir da ZFM.

    :ivar compet_apur: Ano e mês referência do período de apuração
        (AAAA-MM)
    :ivar tp_cred_pres_ibszfm: Classificação de acordo com o art. 450, §
        1º, da LC 214/25 para o cálculo do crédito presumido na ZFM

        0 - Sem crédito presumido; 1 - Bens de consumo final (55%); 2 -
        Bens de capital (75%); 3 - Bens intermediários (90,25%); 4 -
        Bens de informática e outros definidos em legislação (100%).
        OBS: Percentuais definidos no art. 450, § 1º, da LC 214/25 para
        o cálculo do crédito presumido
    :ivar v_cred_pres_ibszfm: Valor do crédito presumido calculado sobre
        o saldo devedor apurado
    """

    compet_apur: XmlPeriod = field(
        metadata={
            "name": "competApur",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "min_inclusive": XmlPeriod("2025-01"),
        }
    )
    tp_cred_pres_ibszfm: TTpCredPresIBSZFM = field(
        metadata={
            "name": "tpCredPresIBSZFM",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    v_cred_pres_ibszfm: str = field(
        metadata={
            "name": "vCredPresIBSZFM",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )


@dataclass(kw_only=True)
class TCredPresOper:
    """
    Tipo Crédito Presumido da Operação.

    :ivar v_bccred_pres: Valor da Base de Cálculo do Crédito Presumido
        da Operação
    :ivar c_cred_pres: Código de Classificação do Crédito Presumido do
        IBS e da CBS
    :ivar g_ibscred_pres: Grupo de Informações do Crédito Presumido
        referente ao IBS, quando aproveitado pelo emitente do documento.
    :ivar g_cbscred_pres: Grupo de Informações do Crédito Presumido
        referente a CBS, quando aproveitado pelo emitente do documento.
    """

    v_bccred_pres: str = field(
        metadata={
            "name": "vBCCredPres",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    c_cred_pres: str = field(
        metadata={
            "name": "cCredPres",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{2})$",
        }
    )
    g_ibscred_pres: TCredPres | None = field(
        default=None,
        metadata={
            "name": "gIBSCredPres",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cbscred_pres: TCredPres | None = field(
        default=None,
        metadata={
            "name": "gCBSCredPres",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TCIBSNFe:
    """
    Tipo CBS IBS Completo NFe.

    :ivar v_bc: Valor do BC
    :ivar g_ibsuf: Grupo de informações do IBS na UF
    :ivar g_ibsmun: Grupo de Informações do IBS no Município
    :ivar v_ibs: Valor do IBS
    :ivar g_cbs: Grupo de Tributação da CBS
    :ivar g_trib_regular: Grupo de informações da Tributação Regular.
        Informar como seria a tributação caso não cumprida a condição
        resolutória/suspensiva. Exemplo 1: Art. 442, §4. Operações com
        ZFM e ALC. Exemplo 2: Operações com suspensão do tributo.
    :ivar g_trib_compra_gov: Grupo de informações da composição do valor
        do IBS e da CBS em compras governamental
    """

    class Meta:
        name = "TCIBS_NFe"

    v_bc: str = field(
        metadata={
            "name": "vBC",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    g_ibsuf: TCIBSNFe.GIBSUF = field(
        metadata={
            "name": "gIBSUF",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    g_ibsmun: TCIBSNFe.GIBSMun = field(
        metadata={
            "name": "gIBSMun",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    v_ibs: str = field(
        metadata={
            "name": "vIBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
        }
    )
    g_cbs: TCIBSNFe.GCBS = field(
        metadata={
            "name": "gCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        }
    )
    g_trib_regular: TTribRegular | None = field(
        default=None,
        metadata={
            "name": "gTribRegular",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_trib_compra_gov: TTribCompraGov | None = field(
        default=None,
        metadata={
            "name": "gTribCompraGov",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )

    @dataclass(kw_only=True)
    class GCBS:
        """
        :ivar p_cbs: Aliquota da CBS (em percentual)
        :ivar g_dif: Grupo de campos do Diferimento
        :ivar g_dev_trib: Grupo de Informações da devolução de tributos
        :ivar g_red: Grupo de campos da redução de aliquota
        :ivar g_alczfmcbs: Grupo de operações em áreas incentivadas
            (ALC/ZFM) - CBS (alíquota zero)

            Grupo de informações para identificação de operações em
            áreas incentivadas (ALC/ZFM) com alíquota zero da CBS,
            conforme arts. 451 e 466 da LC 214/2025, quando fornecedor e
            destinatário estiverem nessas áreas, distinguindo a
            existência de processo aprovado na Suframa.
        :ivar v_cbs: Valor da CBS
        """

        p_cbs: str = field(
            metadata={
                "name": "pCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        g_dif: TDif | None = field(
            default=None,
            metadata={
                "name": "gDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_dev_trib: TDevTrib | None = field(
            default=None,
            metadata={
                "name": "gDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_red: TRed | None = field(
            default=None,
            metadata={
                "name": "gRed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_alczfmcbs: TALCZFMCBSNFe | None = field(
            default=None,
            metadata={
                "name": "gALCZFMCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        v_cbs: str = field(
            metadata={
                "name": "vCBS",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GIBSUF:
        """
        :ivar p_ibsuf: Aliquota do IBS de competência das UF (em
            percentual)
        :ivar g_dif: Grupo de campos do Diferimento
        :ivar g_dev_trib: Grupo de Informações da devolução de tributos
        :ivar g_red: Grupo de campos da redução de aliquota
        :ivar v_ibsuf: Valor do IBS de competência das UF
        """

        p_ibsuf: str = field(
            metadata={
                "name": "pIBSUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        g_dif: TDif | None = field(
            default=None,
            metadata={
                "name": "gDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_dev_trib: TDevTrib | None = field(
            default=None,
            metadata={
                "name": "gDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_red: TRed | None = field(
            default=None,
            metadata={
                "name": "gRed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        v_ibsuf: str = field(
            metadata={
                "name": "vIBSUF",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )

    @dataclass(kw_only=True)
    class GIBSMun:
        """
        :ivar p_ibsmun: Aliquota do IBS Municipal (em percentual)
        :ivar g_dif: Grupo de campos do Diferimento
        :ivar g_dev_trib: Grupo de Informações da devolução de tributos
        :ivar g_red: Grupo de campos da redução de aliquota
        :ivar v_ibsmun: Valor do IBS Municipal
        """

        p_ibsmun: str = field(
            metadata={
                "name": "pIBSMun",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2,4}|[1-9]{1}[0-9]{0,2}(\.[0-9]{2,4})?)$",
            }
        )
        g_dif: TDif | None = field(
            default=None,
            metadata={
                "name": "gDif",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_dev_trib: TDevTrib | None = field(
            default=None,
            metadata={
                "name": "gDevTrib",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        g_red: TRed | None = field(
            default=None,
            metadata={
                "name": "gRed",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
            },
        )
        v_ibsmun: str = field(
            metadata={
                "name": "vIBSMun",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe",
                "white_space": "preserve",
                "pattern": r"^(?:0|0\.[0-9]{2}|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})?)$",
            }
        )


@dataclass(kw_only=True)
class TTribBPe:
    """
    Grupo de informações da Tributação do BPe.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao:
    :ivar g_ibscbs:
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBS | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribCTe:
    """
    Grupo de informações da Tributação do CTe.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao:
    :ivar g_ibscbs:
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBS | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribNF3e:
    """
    Grupo de informações da Tributação da NF3e.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao: Indica se a operação é de doação
    :ivar g_ibscbs:
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBS | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribNFAg:
    """
    Grupo de informações da Tributação da NFAg.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao:
    :ivar g_ibscbs:
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBS | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribNFCom:
    """
    Grupo de informações da Tributação da NFCom.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao: Indica se a operação é de doação
    :ivar g_ibscbs:
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBS | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribNFGas:
    """
    Grupo de informações da Tributação da NFGas.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao:
    :ivar g_ibscbs:
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBS | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribNFCe:
    """
    Grupo de informações da Tributação da NFCe.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao: Indica se a operação é de doação
    :ivar g_ibscbs:
    :ivar g_trib_sn: Grupo de informações da composição do valor do IBS
        e da CBS para o Simples Nacional
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBSNFe | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_trib_sn: TTribSN | None = field(
        default=None,
        metadata={
            "name": "gTribSN",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )


@dataclass(kw_only=True)
class TTribNFe:
    """
    Grupo de informações da Tributação da NFe.

    :ivar cst: Código Situação Tributária do IBS/CBS
    :ivar c_class_trib:
    :ivar ind_doacao: Indica se a operação é de doação
    :ivar g_ibscbs:
    :ivar g_ibscbsmono: Grupo de Informações do IBS e CBS em operações
        com imposto monofásico (CST 620)
    :ivar g_transf_cred: Informar essa opção da Choice para o CST 800
    :ivar g_ajuste_compet: Informar essa opção da Choice para o CST 811
    :ivar g_trib_sn: Grupo de informações da composição do valor do IBS
        e da CBS para o Simples Nacional
    :ivar g_estorno_cred: Informado conforme indicador no cClassTrib
    :ivar g_cred_pres_oper: Crédito Presumido da Operação. Informado
        conforme indicador no cClassTrib.
    :ivar g_cred_pres_ibszfm: Classificação de acordo com o art. 450, §
        1º, da LC 214/25 para o cálculo do crédito presumido na ZFM.
        Informado conforme indicador no cClassTrib.
    """

    cst: str = field(
        metadata={
            "name": "CST",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{3})$",
        }
    )
    c_class_trib: str = field(
        metadata={
            "name": "cClassTrib",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
            "white_space": "preserve",
            "pattern": r"^(?:\d{6})$",
        }
    )
    ind_doacao: TIndDoacao | None = field(
        default=None,
        metadata={
            "name": "indDoacao",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbs: TCIBSNFe | None = field(
        default=None,
        metadata={
            "name": "gIBSCBS",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ibscbsmono: TMonofasia | None = field(
        default=None,
        metadata={
            "name": "gIBSCBSMono",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_transf_cred: TTransfCred | None = field(
        default=None,
        metadata={
            "name": "gTransfCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_ajuste_compet: TAjusteCompet | None = field(
        default=None,
        metadata={
            "name": "gAjusteCompet",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_trib_sn: TTribSN | None = field(
        default=None,
        metadata={
            "name": "gTribSN",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_estorno_cred: TEstornoCred | None = field(
        default=None,
        metadata={
            "name": "gEstornoCred",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cred_pres_oper: TCredPresOper | None = field(
        default=None,
        metadata={
            "name": "gCredPresOper",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
    g_cred_pres_ibszfm: TCredPresIBSZFM | None = field(
        default=None,
        metadata={
            "name": "gCredPresIBSZFM",
            "type": "Element",
            "namespace": "http://www.portalfiscal.inf.br/nfe",
        },
    )
