"""Tests for Grafana."""

from pytest_homeassistant_app import App, OpenPage
from pytest_homeassistant_app.basics import *  # noqa: F403


async def test_works_in_a_browser(shared_app: App, open_page: OpenPage) -> None:
    """Grafana opens, but it gets a 404 for settings that the user doesn't have yet."""
    page = await open_page(shared_app.ingress, check=False)
    await page.get_by_text("Welcome to Grafana").first.wait_for()
