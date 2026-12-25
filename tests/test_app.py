import unittest

from app import app


class GreenLeafAppTests(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()

    def test_home_page(self):
        response = self.app.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, "/login")

    def test_login_page(self):
        response = self.app.get("/login")
        self.assertEqual(response.status_code, 200)

    def test_dashboard_requires_login(self):
        response = self.app.get("/dashboard")
        self.assertEqual(response.status_code, 302)

    def test_products_requires_login(self):
        response = self.app.get("/products")
        self.assertEqual(response.status_code, 302)

    def test_billing_requires_login(self):
        response = self.app.get("/billing")
        self.assertEqual(response.status_code, 302)
    def test_date_filter_requires_login(self):
        response = self.app.get("/reports/date-filter")
        self.assertEqual(response.status_code, 302)

    def test_kpi_requires_login(self):
        response = self.app.get("/kpi")
        self.assertEqual(response.status_code, 302)
    def test_analytics_requires_login(self):
        response = self.app.get("/analytics")
        self.assertEqual(response.status_code, 302)

    def test_suppliers_requires_login(self):
        response = self.app.get("/suppliers")
        self.assertEqual(response.status_code, 302)

    def test_slow_moving_requires_login(self):
        response = self.app.get("/reports/slow-moving")
        self.assertEqual(response.status_code, 302)
if __name__ == "__main__":
    unittest.main()
