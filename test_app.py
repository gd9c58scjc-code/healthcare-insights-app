import unittest

from markupsafe import escape

from app import app, load_summary


class AppRoutesTest(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Healthcare Insurance Insights", response.data)

    def test_findings_page(self):
        response = self.client.get("/findings")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Key Findings", response.data)

    def test_summary_api(self):
        response = self.client.get("/api/summary")
        data = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertIn("record_count", data)
        self.assertIn("descriptive_statistics", data)
        self.assertEqual(len(data["findings"]), 3)

    def test_dashboard_shows_and_serves_both_charts(self):
        """Each chart in summary.json is referenced on the dashboard and the image file loads."""
        page = self.client.get("/").get_data(as_text=True)
        for chart in load_summary()["charts"]:
            self.assertIn(chart["filename"], page)
            image = self.client.get(f"/static/generated/{chart['filename']}")
            self.assertEqual(image.status_code, 200, f"{chart['filename']} is missing")
            self.assertEqual(image.mimetype, "image/png")
            image.close()

    def test_findings_page_shows_each_finding_from_summary(self):
        """The findings page displays the three findings exported by the notebook."""
        page = self.client.get("/findings").get_data(as_text=True)
        for finding in load_summary()["findings"]:
            # Jinja escapes characters such as & in HTML, so compare the escaped text
            self.assertIn(str(escape(finding)), page)

    def test_dashboard_shows_all_four_correlations(self):
        page = self.client.get("/").get_data(as_text=True)
        for label in ("Age and charges", "BMI and charges", "Region and charges", "Sex and charges"):
            self.assertIn(label, page)
        for value in load_summary()["correlations"].values():
            self.assertIn(f"{value:.4f}", page)


if __name__ == "__main__":
    unittest.main()
