import os

import pytest
from e2b import Sandbox
from langchain_tests.integration_tests import SandboxIntegrationTests

from langchain_bead import E2BSandbox, sandbox_options


class TestBeadSandbox(SandboxIntegrationTests):
    @pytest.fixture(scope="class")
    def sandbox(self):
        lane = os.environ.get("BEAD_TEST_LANE", "langchain-bead-ci")
        with Sandbox.create(
            timeout=900, metadata={"lane": lane}, **sandbox_options()
        ) as sandbox:
            print(f"Sandbox ID {sandbox.sandbox_id}", flush=True)
            yield E2BSandbox(sandbox=sandbox)
