from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

__NAMESPACE__ = "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico"


@dataclass(kw_only=True)
class MdfeCabecMsg:
    class Meta:
        name = "mdfeCabecMsg"
        namespace = (
            "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico"
        )

    c_uf: str | None = field(
        default=None,
        metadata={
            "name": "cUF",
            "type": "Element",
        },
    )
    versao_dados: str | None = field(
        default=None,
        metadata={
            "name": "versaoDados",
            "type": "Element",
        },
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class MdfeDadosMsg:
    class Meta:
        name = "mdfeDadosMsg"
        namespace = (
            "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico"
        )

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class MdfeStatusServicoMDFResult:
    class Meta:
        name = "mdfeStatusServicoMDFResult"
        namespace = (
            "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico"
        )

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class MDFeStatusServicoSoap12mdfeStatusServicoMDFinput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: MDFeStatusServicoSoap12mdfeStatusServicoMDFinput.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: MDFeStatusServicoSoap12mdfeStatusServicoMDFinput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Header:
        mdfe_cabec_msg: MdfeCabecMsg = field(
            metadata={
                "name": "mdfeCabecMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico",
            }
        )
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )

    @dataclass(kw_only=True)
    class Body:
        mdfe_dados_msg: MdfeDadosMsg = field(
            metadata={
                "name": "mdfeDadosMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico",
            }
        )


@dataclass(kw_only=True)
class MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Header:
        mdfe_cabec_msg: MdfeCabecMsg = field(
            metadata={
                "name": "mdfeCabecMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico",
            }
        )
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )

    @dataclass(kw_only=True)
    class Body:
        mdfe_status_servico_mdfresult: MdfeStatusServicoMDFResult | None = (
            field(
                default=None,
                metadata={
                    "name": "mdfeStatusServicoMDFResult",
                    "type": "Element",
                    "namespace": "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico",
                },
            )
        )
        fault: (
            MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            code: MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput.Body.Fault.Code = field(
                metadata={
                    "name": "Code",
                    "type": "Element",
                }
            )
            reason: MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput.Body.Fault.Reason = field(
                metadata={
                    "name": "Reason",
                    "type": "Element",
                }
            )
            node: str | None = field(
                default=None,
                metadata={
                    "name": "Node",
                    "type": "Element",
                },
            )
            role: str | None = field(
                default=None,
                metadata={
                    "name": "Role",
                    "type": "Element",
                },
            )
            detail: object | None = field(
                default=None,
                metadata={
                    "name": "Detail",
                    "type": "Element",
                },
            )

            @dataclass(kw_only=True)
            class Code:
                value: QName = field(
                    metadata={
                        "name": "Value",
                        "type": "Element",
                    }
                )
                subcode: (
                    MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput.Body.Fault.Code.Subcode
                    | None
                ) = field(
                    default=None,
                    metadata={
                        "name": "Subcode",
                        "type": "Element",
                    },
                )

                @dataclass(kw_only=True)
                class Subcode:
                    value: QName = field(
                        metadata={
                            "name": "Value",
                            "type": "Element",
                        }
                    )

            @dataclass(kw_only=True)
            class Reason:
                text: list[str] = field(
                    default_factory=list,
                    metadata={
                        "name": "Text",
                        "type": "Element",
                    },
                )


class MDFeStatusServicoSoap12mdfeStatusServicoMDF:
    style = "document"
    location = "https://mdfe.svrs.rs.gov.br/ws/MDFeStatusServico/MDFeStatusServico.asmx"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.portalfiscal.inf.br/mdfe/wsdl/MDFeStatusServico/mdfeStatusServicoMDF"
    input = MDFeStatusServicoSoap12mdfeStatusServicoMDFinput
    output = MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput
