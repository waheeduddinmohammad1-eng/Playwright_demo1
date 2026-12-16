from pathlib import Path
import base64
import allure
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Capture screenshot only when the test fails
    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:
            try:
                screenshot_dir = Path("screenshots")
                screenshot_dir.mkdir(exist_ok=True)

                screenshot_file = screenshot_dir / "failure.png"

                # Capture screenshot
                screenshot_bytes = page.screenshot(
                    full_page=True,
                    timeout=0
                )

                screenshot_file.write_bytes(screenshot_bytes)

                # Convert screenshot to Base64
                encoded_image = base64.b64encode(
                    screenshot_bytes
                ).decode("utf-8")

                # Embed image directly in HTML report
                pytest_html = item.config.pluginmanager.getplugin("html")

                if pytest_html:
                    extra = getattr(report, "extras", [])

                    extra.append(
                        pytest_html.extras.html(
                            f'<div><h3>Failure Screenshot</h3>'
                            f'<img src="data:image/png;base64,{encoded_image}" '
                            f'style="max-width:100%;"></div>'
                        )
                    )

                #Attach to Allure Report
                allure.attach.file(
                    screenshot_file,
                    name="Failure Screenshot",
                    attachment_type=allure.attachment_type.PNG
                )
                report.extras = extra

                print(f"\nFailure screenshot saved: {screenshot_file}")

            except Exception as error:
                print(f"\nScreenshot capture failed: {error}")




