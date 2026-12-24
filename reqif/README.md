# [Requirements Interchange Format](https://www.omg.org/spec/ReqIF)

RIF/ReqIF is an XML file format that can be used to exchange requirements, along with
its associated metadata, between software tools from different vendors. The requirements
exchange format also defines a workflow for transmitting the status of requirements
between partners.

## CodeGen

This suite is very complex with a lot of circular imports. The only way to produce valid
python dataclass models is through the `--structure-style namespaces` option that groups
classes by target namespace.

Test the models with mypy and verify the serializer output.

## Invoke Commands

```console
$ inv reqif.build
$ inv reqif.test
$ inv reqif.mypy
```
