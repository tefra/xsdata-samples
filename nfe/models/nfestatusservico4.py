from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

__NAMESPACE__ = "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4"


@dataclass(kw_only=True)
class NfeDadosMsg:
    class Meta:
        name = "nfeDadosMsg"
        namespace = "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class NfeResultMsg:
    class Meta:
        name = "nfeResultMsg"
        nillable = True
        namespace = "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )


@dataclass(kw_only=True)
class NFeStatusServico4Soap12nfeStatusServicoNFinput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: NFeStatusServico4Soap12nfeStatusServicoNFinput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: NFeStatusServico4Soap12nfeStatusServicoNFinput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        nfe_dados_msg: NfeDadosMsg = field(
            metadata={
                "name": "nfeDadosMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )


@dataclass(kw_only=True)
class NFeStatusServico4Soap12nfeStatusServicoNFoutput:
    class Meta:
        name = "Envelope"
        namespace = "http://www.w3.org/2003/05/soap-envelope"

    header: NFeStatusServico4Soap12nfeStatusServicoNFoutput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: NFeStatusServico4Soap12nfeStatusServicoNFoutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        nfe_result_msg: NfeResultMsg | None = field(
            default=None,
            metadata={
                "name": "nfeResultMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4",
                "nillable": True,
            },
        )
        fault: (
            NFeStatusServico4Soap12nfeStatusServicoNFoutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            code: NFeStatusServico4Soap12nfeStatusServicoNFoutput.Body.Fault.Code = field(
                metadata={
                    "name": "Code",
                    "type": "Element",
                }
            )
            reason: NFeStatusServico4Soap12nfeStatusServicoNFoutput.Body.Fault.Reason = field(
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
                    NFeStatusServico4Soap12nfeStatusServicoNFoutput.Body.Fault.Code.Subcode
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

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )


@dataclass(kw_only=True)
class NFeStatusServico4SoapnfeStatusServicoNFinput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: NFeStatusServico4SoapnfeStatusServicoNFinput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: NFeStatusServico4SoapnfeStatusServicoNFinput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        nfe_dados_msg: NfeDadosMsg = field(
            metadata={
                "name": "nfeDadosMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )


@dataclass(kw_only=True)
class NFeStatusServico4SoapnfeStatusServicoNFoutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: NFeStatusServico4SoapnfeStatusServicoNFoutput.Header | None = (
        field(
            default=None,
            metadata={
                "name": "Header",
                "type": "Element",
            },
        )
    )
    body: NFeStatusServico4SoapnfeStatusServicoNFoutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        nfe_result_msg: NfeResultMsg | None = field(
            default=None,
            metadata={
                "name": "nfeResultMsg",
                "type": "Element",
                "namespace": "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4",
                "nillable": True,
            },
        )
        fault: (
            NFeStatusServico4SoapnfeStatusServicoNFoutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: QName = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: object | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )


class NFeStatusServico4Soap12nfeStatusServicoNF:
    style = "document"
    location = (
        "https://nfe.svrs.rs.gov.br/ws/NfeStatusServico/NfeStatusServico4.asmx"
    )
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4/nfeStatusServicoNF"
    input = NFeStatusServico4Soap12nfeStatusServicoNFinput
    output = NFeStatusServico4Soap12nfeStatusServicoNFoutput


class NFeStatusServico4SoapnfeStatusServicoNF:
    style = "document"
    location = (
        "https://nfe.svrs.rs.gov.br/ws/NfeStatusServico/NfeStatusServico4.asmx"
    )
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.portalfiscal.inf.br/nfe/wsdl/NFeStatusServico4/nfeStatusServicoNF"
    input = NFeStatusServico4SoapnfeStatusServicoNFinput
    output = NFeStatusServico4SoapnfeStatusServicoNFoutput
