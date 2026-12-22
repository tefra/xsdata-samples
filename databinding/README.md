# W3C [XML Schema Patterns for Databinding](https://www.w3.org/2002/ws/databinding/examples/6/09/)

Small examples the W3C working group wrote to test databinding tools. Each one covers a
single schema pattern and is a wsdl operation with one or more SOAP 1.1 messages.

## CodeGen

- Document style wsdl with 270 operations
- Every message is parsed, serialized, validated against the schema and compared to
  `output`
- Messages that are invalid against their own schema are skipped

## Known limitations

- `NillableOptionalElement01` is an expected failure. An absent element and one with
  `xsi:nil` are both parsed as `None`, so an absent nillable element is written as
  `xsi:nil`
- All messages have an empty `Header` that xsdata rejects, the test removes it

## Sources

The W3C working group closed in 2009 and there is no git repository to include, the
files come from the 2008 test suite archive, under `databinding/examples/6/09`.

- [Working group](https://www.w3.org/2002/ws/databinding/)
- [Examples](https://www.w3.org/2002/ws/databinding/examples/6/09/)
- [Test suite](https://www.w3.org/2002/ws/databinding/testsuite/)
- [Test suite archive](https://www.w3.org/2002/ws/databinding/testsuite/releases/testsuite-latest.zip)
- [Basic patterns](https://www.w3.org/TR/xmlschema-patterns/) and
  [advanced patterns](https://www.w3.org/TR/xmlschema-patterns-advanced/) specifications

The files we use

- `samples/examples-soap11.xml` is the original file
- `schemas/examples.wsdl` is generated from `examples.xml` with the W3C stylesheet

```console
$ xsltproc --stringparam exclude ":TargetNamespace::NoTargetNamespace:..." \
    examples2wsdl.xsl examples.xml > schemas/examples.wsdl
```

The full list of the 23 excluded examples is at the top of the generated wsdl. They
don't work in a single wsdl, because they

- import or include other schemas
- declare their own `xs:schema`, which the stylesheet drops
- reference types, elements or attributes without a prefix

## Invoke Commands

```console
$ inv databinding.build
$ inv databinding.test
$ inv databinding.mypy
```

## License

The W3C material is under the
[W3C Document License](https://www.w3.org/copyright/document-license-2023/), the full
text is in [LICENSE.md](LICENSE.md).

- `samples/examples-soap11.xml` is an unmodified copy
- `schemas/examples.wsdl`, `models` and `output` are derived from the W3C examples

Copyright © 2006 W3C® (MIT, ERCIM, Keio), All Rights Reserved.

Copyright © 2023 W3C®. This software or document includes material copied from or
derived from
[Examples - XML Schema Patterns for Databinding](https://www.w3.org/2002/ws/databinding/examples/6/09/).

This is not an official W3C test suite and the results are not a claim of conformance.
