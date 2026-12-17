"""The sticky header stays above the page with a single hairline, no shadow."""

import pytest
from playwright.sync_api import Page


@pytest.mark.parametrize("tabs", [False, True])
@pytest.mark.parametrize("dark", [False, True])
def test_sticky_header_edge(
    page: Page, local_deployment: str, tabs: bool, dark: bool
):
    page.set_viewport_size({"width": 1440, "height": 1000})
    page.goto(
        local_deployment + "/mewbo_components/", wait_until="networkidle"
    )
    geometry = page.locator(".mewbo-header").evaluate(
        """(header, {tabs, dark}) => {
          document.documentElement.classList.toggle('dark', dark);
          const rail = header.querySelector('.ms-header-tabs');
          if (!tabs) {
            rail.remove();
            document.body.classList.remove('ms-has-header-tabs');
          }
          scrollTo({top: 450, behavior: 'instant'});
          const r = header.getBoundingClientRect();
          const edge = getComputedStyle(tabs ? rail : header);
          return {top: r.top, shadow: getComputedStyle(header).boxShadow,
            edge: edge.borderBottomWidth, color: edge.borderBottomColor,
            fill: edge.backgroundColor,
            onTop: header.contains(document.elementFromPoint(700, r.bottom - 8))};
        }""",
        {"tabs": tabs, "dark": dark},
    )
    assert geometry["shadow"] == "none"
    assert geometry["edge"] == "1px"
    assert geometry["color"] != geometry["fill"]
    assert geometry["top"] == 0
    assert geometry["onTop"]
