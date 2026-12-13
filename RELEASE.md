# Release to PyPI

Connect the repository to the bead GitHub App for the package and release
workflows. Set the repository's `BEAD_API_KEY` secret for the manually
dispatched sandbox suite.

## Register the publisher

The PyPI account that will own the project adds a GitHub Trusted Publisher
under [Publishing](https://pypi.org/manage/account/publishing/). Use these
fields for the pending publisher.

| Field | Value |
| --- | --- |
| PyPI project name | `langchain-bead` |
| Owner | `kodeine` |
| Repository name | `langchain-bead` |
| Workflow name | `release.yml` |
| Environment name | `pypi` |

## Publish a release

1. Verify the package checks and the LangChain sandbox suite on the release
   commit.
2. Once authorized to publish, publish the GitHub release with a tag that
   matches the package version.

   ```bash
   gh release create v0.0.1 --repo kodeine/langchain-bead --target main --title v0.0.1 --generate-notes
   ```

3. Confirm that the release workflow uploaded the wheel and source archive.
   Install the PyPI release in a fresh environment and run the README example.
4. File an Integration listing issue with the package and README links.
   [LangChain listing form](https://github.com/langchain-ai/docs/issues/new?template=06-integration-submission.yml)
