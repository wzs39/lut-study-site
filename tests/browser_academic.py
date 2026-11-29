"""Focused acceptance for responsive academic diagrams and their controls."""
import importlib.util
from pathlib import Path
from playwright.sync_api import sync_playwright

spec = importlib.util.spec_from_file_location('smoke', Path(__file__).with_name('browser_smoke.py'))
smoke = importlib.util.module_from_spec(spec)
spec.loader.exec_module(smoke)


def main():
    paths = [
        'c/30565/families-cartesian-relations.html',
        'c/30352/ch03-strings-comments.html',
        'c/62/t2-limits-continuity.html',
        'c/80/ch1-arc-polar.html',
        'c/86/project-pipeline-ai-declaration.html',
    ]
    with smoke.site() as base, sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for theme in ['light', 'dark']:
            for width in [320, 768, 1440]:
                context = browser.new_context(viewport={'width': width, 'height': 1000}, color_scheme=theme)
                page = context.new_page()
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                for path in paths:
                    page.goto(base + path)
                    page.wait_for_selector('article[data-lecture-id]')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'), (path, theme, width)
                    for graphic in page.locator('article svg').all():
                        assert graphic.get_attribute('viewBox'), path
                        assert graphic.evaluate('(e) => {const f=e.closest("figure");return (f||e).getBoundingClientRect().right <= innerWidth + 1;}'), path
                        if width == 320 and graphic.locator('xpath=ancestor::figure').count():
                            assert graphic.evaluate('(e) => e.getBoundingClientRect().width >= e.viewBox.baseVal.width - 1'), path
                    for figure in page.locator('article figure[data-diagram-width]').all():
                        assert figure.evaluate('(e) => e.getBoundingClientRect().right <= innerWidth + 1'), path
                        if width == 320:
                            assert figure.locator('img').evaluate('(e) => e.getBoundingClientRect().width >= 799'), path
                            assert figure.get_attribute('role') == 'region'
                    demo = page.locator('[data-limit-proof]')
                    if demo.count():
                        slider = demo.locator('input')
                        slider.fill('0.1')
                        assert '0.05' in demo.locator('output').inner_text()
                        assert '所有 ε > 0' in demo.locator('.demo-proof').inner_text()
                        slider.fill('1.5')
                        assert '0.75' in demo.locator('output').inner_text()
                        demo.locator('button').click()
                        assert slider.input_value() == '1'
                        page.emulate_media(media='print')
                        assert not slider.is_visible()
                        assert demo.locator('.demo-proof').is_visible()
                        page.emulate_media(media='screen')
                    if width == 320 and 'project-pipeline' in path:
                        figure = page.locator('figure[data-diagram-width]').first
                        figure.focus()
                        assert page.evaluate('(el) => document.activeElement===el', figure.element_handle())
                assert not errors, errors
                context.close()
        browser.close()
    print('PASS: academic pages at 3 widths x 2 themes; epsilon/delta control boundaries, reset and print proof')


if __name__ == '__main__':
    main()
