# [MathML](https://www.w3.org/TR/MathML3/) - Mathematical notation

The W3C schema of MathML 3, for presentation and content markup.

## CodeGen

This suite is testing groups that lead back to each other: the group `semantics` has an
element with an unnamed type, that type uses the group `MathExpression`, and
`MathExpression` uses `semantics` again.

- Auto generated models with namespaces style
- Generated from the folder and not from `mathml3.xsd`, the order of the files matters.
  In the folder `semantics` comes first, and that used to stop with
  `Missing inner class`
- Compound fields, the order of the elements is lost without them
- The samples are written for MathML 4, the ones that aren't valid for MathML 3 are
  skipped
- The output is validated against the schema and has the same elements as the sample, in
  the same order. The validator is
  [xmlschema](https://github.com/sissaschool/xmlschema), lxml rejects the content model
  of `apply`

## Limitations

- MathML 4 isn't tested, its schema imports an `svg.xsd` that isn't in the repository

## Sources

- [w3c/mathml-schema](https://github.com/w3c/mathml-schema), the schemas and the
  samples, included as a git submodule. The repository has no license file, the
  [published schemas](https://www.w3.org/Math/XMLSchema/) are under the
  [W3C Software and Document License](https://www.w3.org/copyright/software-license/)

## Invoke Commands

```console
$ inv mathml.build
$ inv mathml.test
$ inv mathml.mypy
```
