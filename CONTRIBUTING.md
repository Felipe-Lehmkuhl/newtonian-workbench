# Contributing

Bug reports and small, focused improvements are welcome. Please include a
minimal reproducer, the Python version, expected behavior and actual output.
For numerical changes, include units, assumptions and a reference calculation.

1. Fork and clone the repository.
2. Create a feature branch.
3. Run `python -m unittest discover -s tests -v` from its root.
4. Add tests for changed behavior, including relevant boundary conditions.
5. Open a pull request describing the change and its limitations.

New code should be readable, typed where helpful, and not require extra runtime
dependencies without a clear justification. Do not include private credentials,
personal files, unlicensed CAD, or claims of hardware validation without evidence.
Contributions are released under the repository's MIT license.
