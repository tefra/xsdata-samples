# xsData samples

Real XML schemas and documents that test the code
[xsdata](https://github.com/tefra/xsdata) generates.

![build](https://github.com/tefra/xsdata-samples/workflows/build/badge.svg)

Each folder is a suite with its schemas, xsdata configuration, generated models and
tests. The tests parse the documents and write them back. Most also validate the result
with the schema.

## Suites

| Suite                      | What it is                                  |
| -------------------------- | ------------------------------------------- |
| [aixm](aixm)               | AIXM, aeronautical data                     |
| [autosar](autosar)         | AUTOSAR, car software                       |
| [bpmn](bpmn)               | BPMN, business processes                    |
| [cda](cda)                 | HL7 CDA, clinical documents                 |
| [crossref](crossref)       | Crossref, metadata of publications          |
| [databinding](databinding) | W3C databinding patterns, with SOAP         |
| [datexii](datexii)         | DATEX II, road traffic                      |
| [ewp](ewp)                 | Erasmus Without Paper, student exchange     |
| [generali](generali)       | Generali, insurance services                |
| [ihe](ihe)                 | IHE ITI, health record exchange, with SOAP  |
| [ipxact](ipxact)           | IP-XACT, chip design                        |
| [lido](lido)               | LIDO, museum objects                        |
| [mathml](mathml)           | MathML, mathematical notation               |
| [musicxml](musicxml)       | MusicXML, sheet music, from a DTD           |
| [netex](netex)             | NeTEx, public transport timetables          |
| [nfe](nfe)                 | NF-e, Brazilian e-invoices                  |
| [npo](npo)                 | NPO, Dutch public broadcasting              |
| [ooxml](ooxml)             | Office Open XML, Word, Excel and PowerPoint |
| [reqif](reqif)             | ReqIF, requirements                         |
| [rpc](rpc)                 | RPC style WSDL                              |
| [sabre](sabre)             | Sabre, flight search                        |
| [sdmx_ml](sdmx_ml)         | SDMX-ML, statistical data                   |
| [siri](siri)               | SIRI, real-time public transport, with SOAP |
| [spacex](spacex)           | SpaceX API, from JSON                       |
| [spring](spring)           | Spring Integration, configuration files     |
| [tpdb](tpdb)               | TPDB, termination problems                  |
| [ubl](ubl)                 | UBL, orders and invoices                    |
| [voko](voko)               | Voko, dictionary articles, from a DTD       |

## Setup

```console
$ git clone https://github.com/tefra/xsdata-samples
$ cd xsdata-samples
$ mise run install
```

Without [mise](https://mise.jdx.dev), create a virtual environment and run
`pip install -r requirements.txt`.

Some suites keep their schemas in git submodules. Get only the ones you need:

```console
$ git submodule update --init netex
```

## Run a suite

```console
$ inv ubl.build   # generate the models
$ inv ubl.test    # run the tests
$ inv ubl.mypy    # check the types
$ inv ubl         # all three
```

`inv build`, `inv test` and `inv mypy` run every suite at once, and need a lot of
memory.

The models and the outputs are committed, so a change in xsdata shows up in the diff.
