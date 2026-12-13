# First release
Connect the repository to the bead GitHub App to run the included GitHub Actions workflow. Set the repository's `BEAD_API_KEY` secret for the manually dispatched sandbox suite.

- Verify the package checks and the LangChain sandbox suite on the release commit.
- Confirm that the operator's PyPI account has permission to create
  `langchain-bead`. Enable two-factor authentication and provide the token as
  `UV_PUBLISH_TOKEN`. For later releases, use a project-scoped token or
  configure PyPI Trusted Publishing for `kodeine/langchain-bead`.
- At publication, make `kodeine/langchain-bead` public so the package's project
  links resolve for users.
- Build, check, and upload the first release.

  ```bash
  uv build --out-dir dist
  uv run --python 3.14 --group test twine check --strict dist/*
  uv publish dist/langchain_bead-0.0.1-py3-none-any.whl dist/langchain_bead-0.0.1.tar.gz
  ```

- Install the PyPI release in a fresh environment and run the README example.
- File an Integration listing issue with the package and README links.
  [LangChain listing form](https://github.com/langchain-ai/docs/issues/new?template=06-integration-submission.yml)
