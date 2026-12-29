# [Spring Integration](https://spring.io/projects/spring-integration) - Configuration files

The XML configuration of the Java framework Spring Integration: channels, endpoints and
the messages between them.

## CodeGen

This suite is testing a group that leads back to itself, with an element name that
repeats inside it: a `chain` has the group `chain-elements-group`, which has a `chain`
again.

- Auto generated models with namespaces style
- Compound fields, the elements of a configuration can be in any order
- The class of `metaType` is renamed, it clashes with the element `meta`
- The schemas import each other without a location, all three are passed to the
  generator
- The output is validated against the schemas and has the same elements as the sample,
  in the same order

## Limitations

- Only the documents that validate against the three schemas are included, most of the
  others use more Spring schemas

## Sources

- [spring-projects/spring-integration](https://github.com/spring-projects/spring-integration)
  at the `v7.2.1` tag, `spring-integration.xsd` and the samples, from the `src/test`
  folders.
  [Apache License 2.0](https://github.com/spring-projects/spring-integration/blob/v7.2.1/LICENSE)
- [spring-projects/spring-framework](https://github.com/spring-projects/spring-framework)
  at the `v7.1.1` tag, `spring-beans.xsd` and `spring-tool.xsd`.
  [Apache License 2.0](https://github.com/spring-projects/spring-framework/blob/v7.1.1/LICENSE)

All the files are unmodified copies. To update them, check out the new tags and run:

```console
$ python -m spring.update path/to/spring-integration path/to/spring-framework
```

## Invoke Commands

```console
$ inv spring.build
$ inv spring.test
$ inv spring.mypy
```
