import unittest

from fastapi.testclient import TestClient

from pqc_openvpn_pki_api.config import Settings
from pqc_openvpn_pki_api.main import create_app


class TestHealthEndpoint(unittest.TestCase):
    def setUp(self) -> None:
        settings = Settings(
            environment="testing",
            _env_file=None,
        )

        self.client = TestClient(create_app(settings))
        self.addCleanup(self.client.close)

    def test_liveness(self) -> None:
        response = self.client.get("/api/v1/health/live")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_production_docs_disabled(self) -> None:
        settings = Settings(
            environment="production",
            _env_file=None,
        )

        with TestClient(create_app(settings)) as client:
            response = client.get("/docs")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
