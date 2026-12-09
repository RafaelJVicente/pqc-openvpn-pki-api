import unittest

from fastapi.testclient import TestClient

from pqc_openvpn_pki_api.config import Settings
from pqc_openvpn_pki_api.main import create_app


class TestLandingPage(unittest.TestCase):
    def setUp(self) -> None:
        settings = Settings(
            environment="testing",
            _env_file=None,
        )

        self.client = TestClient(create_app(settings))
        self.addCleanup(self.client.close)

    def test_landing_page(self) -> None:
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "text/html",
            response.headers["content-type"],
        )

    def test_swagger_link(self) -> None:
        response = self.client.get("/")

        self.assertIn('href="./docs"', response.text)

    def test_redoc_link(self) -> None:
        response = self.client.get("/")

        self.assertIn('href="./redoc"', response.text)

    def test_swagger_available(self) -> None:
        response = self.client.get("/docs")

        self.assertEqual(response.status_code, 200)

    def test_redoc_available(self) -> None:
        response = self.client.get("/redoc")

        self.assertEqual(response.status_code, 200)

    def test_landing_page_not_in_openapi_schema(self) -> None:
        response = self.client.get("/openapi.json")

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("/", response.json()["paths"])

    def test_landing_page_disabled_in_production(self) -> None:
        settings = Settings(
            environment="production",
            _env_file=None,
        )

        with TestClient(create_app(settings)) as client:
            response = client.get("/")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
