import os

import pytest
from selenium import webdriver

driver=None
def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="browser selection")



@pytest.fixture(scope="class")
def browserInstance(request):
    global driver
    browser_name=request.config.getoption("browser_name")
    if browser_name=="chrome":
        driver = webdriver.Chrome()

    elif browser_name=="firefox":
        driver = webdriver.Firefox()
        driver.implicitly_wait(10)

    elif browser_name=="edge":
        driver = webdriver.Edge()
    driver.implicitly_wait(10)
    yield driver
    driver.close()

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(item):
        """
        Take screenshot and attach to HTML report on failure
        """
        pytest_html = item.config.pluginmanager.getplugin('html')
        outcome = yield
        report = outcome.get_result()

        if report.when in ("setup", "call") and report.failed:
            if driver:
                reports_dir = os.path.join(os.getcwd(), "reports")
                os.makedirs(reports_dir, exist_ok=True)

                file_name = os.path.join(
                    reports_dir,
                    report.nodeid.replace("::", "_") + ".png"
                )

                driver.get_screenshot_as_file(file_name)

                if pytest_html:
                    extra = getattr(report, "extras", [])
                    html = (
                               '<div>'
                               '<img src="%s" alt="screenshot" '
                               'style="width:300px;height:200px;" '
                               'onclick="window.open(this.src)" align="right"/>'
                               '</div>'
                           ) % file_name
                    extra.append(pytest_html.extras.html(html))
                    report.extras = extra
