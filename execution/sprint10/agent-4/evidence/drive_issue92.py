"""Drive the patched Shiny app through upload, tests, review, and export."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
URL = sys.argv[2]
CSV = Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)


def shot(page, name):
    page.screenshot(path=str(OUT / name), full_page=True)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={'width': 1440, 'height': 900})
        page.goto(URL, wait_until='domcontentloaded')
        page.wait_for_timeout(1000)
        page.get_by_role('tab', name='1. Upload').click()
        shot(page, '01-upload.png')

        page.locator('input[type=file]').set_input_files(str(CSV))
        page.get_by_role('tab', name='2. Define format').click()
        page.get_by_text('Separate columns (wide format)').wait_for(timeout=20000)
        shot(page, '02-format.png')
        page.get_by_text('Separate columns (wide format)').click()
        page.locator('#btn_confirm_format').click()
        page.get_by_role('tab', name='3. Test data').click()
        page.get_by_text('Plausible limits').wait_for()
        shot(page, '03-tests-available.png')

        page.locator('input[value=plausible_limits]').check()
        page.locator('input[value=extreme_values]').check()
        page.locator('#btn_test_move').click()
        page.get_by_text('Configure selected tests').wait_for()

        # Accordions start collapsed, so the number inputs are not visible.
        # Shiny reads them on change. pH is 6 to 9. Temp is 0 to 30.
        # Two standard deviations makes 14.0 and 0.2 fail both tests, and 9.5
        # fail only the range test.
        def set_number(element_id, value):
            page.evaluate(
                """([id, value]) => {
                    const el = document.getElementById(id);
                    el.value = value;
                    el.dispatchEvent(new Event('change', { bubbles: true }));
                }""",
                [element_id, value],
            )

        ids = page.eval_on_selector_all(
            'input[id$="_minimum"], input[id$="_maximum"], input[id$="_number_of_standard_deviations"]',
            'els => els.map(el => el.id)',
        )
        for element_id in ids:
            if element_id.endswith('_number_of_standard_deviations'):
                set_number(element_id, '2')
            elif '_pH_' in element_id and element_id.endswith('_minimum'):
                set_number(element_id, '6')
            elif '_pH_' in element_id and element_id.endswith('_maximum'):
                set_number(element_id, '9')
            elif element_id.endswith('_minimum'):
                set_number(element_id, '0')
            elif element_id.endswith('_maximum'):
                set_number(element_id, '30')
        page.wait_for_timeout(300)
        shot(page, '04-tests-configured.png')

        page.locator('#btn_od').click()
        page.get_by_role('tab', name='4. Review outliers').click()
        page.locator('#review_plot').get_by_text('Multiple tests').wait_for(timeout=20000)
        shot(page, '05-review-before-clear.png')

        # The review plot sends a box selection through Shiny.setInputValue.
        # Select the two pH points that failed both tests (rows 10 and 11).
        page.evaluate(
            """() => {
                Shiny.setInputValue('review_plot_selected', [10, 11], {priority: 'event'});
            }"""
        )
        page.wait_for_timeout(500)
        page.locator('#btn_clear_flags').click()
        page.locator('#review_plot').get_by_text('Cleared by reviewer').wait_for(timeout=10000)
        shot(page, '06-review-after-clear.png')

        page.evaluate(
            """() => {
                Shiny.setInputValue('review_plot_selected', [10, 11], {priority: 'event'});
            }"""
        )
        page.wait_for_timeout(400)
        page.locator('#btn_clear_flags').click()
        page.wait_for_timeout(400)
        shot(page, '07-review-clear-again.png')

        page.evaluate(
            """() => {
                Shiny.setInputValue('review_plot_selected', [9], {priority: 'event'});
            }"""
        )
        page.wait_for_timeout(400)
        page.locator('#btn_toggle_flag').click()
        page.wait_for_timeout(600)
        shot(page, '08-review-single-test-cleared.png')

        page.evaluate(
            """() => {
                Shiny.setInputValue('review_plot_selected', [0], {priority: 'event'});
            }"""
        )
        page.wait_for_timeout(400)
        page.locator('#btn_toggle_flag').click()
        page.locator('#review_plot').get_by_text('Manually flagged').wait_for(timeout=10000)
        shot(page, '09-review-manual-flag.png')

        page.locator('#btn_undo_flag').click()
        page.wait_for_timeout(600)
        shot(page, '10-review-undo.png')
        page.locator('#btn_redo_flag').click()
        page.locator('#review_plot').get_by_text('Manually flagged').wait_for(timeout=10000)
        shot(page, '11-review-redo.png')

        page.get_by_role('tab', name='3. Test data').click()
        page.locator('#btn_od').click()
        page.wait_for_timeout(2000)
        page.get_by_role('tab', name='4. Review outliers').click()
        page.locator('#review_plot').get_by_text('Cleared by reviewer').wait_for(timeout=10000)
        page.locator('#review_plot').get_by_text('Manually flagged').wait_for(timeout=10000)
        shot(page, '12-review-after-rerun.png')

        page.get_by_role('tab', name='5. Export').click()
        page.get_by_text('pH_reviewer').wait_for(timeout=10000)
        shot(page, '13-export.png')
        with page.expect_download(timeout=15000) as download_info:
            page.locator('#download_data').click()
        download_info.value.save_as(str(OUT / 'exported.csv'))
        browser.close()


if __name__ == '__main__':
    main()
