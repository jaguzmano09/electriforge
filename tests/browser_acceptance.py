"""Two-stage Windows browser acceptance using installed Microsoft Edge."""

import sys
from pathlib import Path

from playwright.sync_api import Browser, Playwright, sync_playwright

FIXTURE = Path(__file__).parent / "fixtures" / "synthetic_roof_note.txt"
PROJECT_URL_FILE = Path(".m1-browser-project-url")


def browser() -> tuple[Playwright, Browser]:
    playwright = sync_playwright().start()
    instance = playwright.chromium.launch(channel="msedge", headless=True)
    return playwright, instance


def create(base_url: str) -> None:
    playwright, instance = browser()
    page = instance.new_page()
    page.goto(base_url)
    page.get_by_label("Nombre del proyecto").fill("Taller Horizonte — cubierta piloto")
    page.get_by_label("Objetivo").fill("Organizar información de cubierta para un análisis futuro.")
    page.get_by_label("Alcance inicial").fill(
        "Inventariar dimensiones, restricciones y fuentes disponibles."
    )
    page.get_by_label("Exclusiones conocidas").fill(
        "Sin dimensionamiento ni cálculos en esta etapa."
    )
    page.get_by_role("button", name="Crear espacio").click()
    page.get_by_label("Nueva actividad").fill("Revisar los datos disponibles")
    page.get_by_role("button", name="Añadir").click()
    entries = (
        ("Longitud del borde A", "8.4", "m", "Synthetic survey note S-01", "confirmed"),
        ("Franja libre de acceso", "0.8", "m", "Synthetic scenario assumption", "assumed"),
        (
            "Demanda eléctrica anual",
            "",
            "kWh/year",
            "Not supplied; pending project input",
            "pending",
        ),
    )
    for name, value, unit, source, state in entries:
        page.get_by_label("Nombre del dato").fill(name)
        if value:
            page.get_by_label("Valor").fill(value)
        page.get_by_label("Unidad").fill(unit)
        page.get_by_label("Estado").select_option(state)
        page.get_by_label("Fuente o motivo").fill(source)
        page.get_by_role("button", name="Guardar dato").click()
    page.get_by_label("Seleccionar archivo").set_input_files(str(FIXTURE.resolve()))
    page.get_by_role("button", name="Adjuntar archivo").click()
    PROJECT_URL_FILE.write_text(page.url, encoding="utf-8")
    assert "Sin valor" in page.locator("main").inner_text()
    assert "Asistente apagado" in page.locator("main").inner_text()
    instance.close()
    playwright.stop()
    print("PASS: browser created synthetic project, plan, three inputs and sample attachment")


def verify_after_restart(base_url: str) -> None:
    project_url = PROJECT_URL_FILE.read_text(encoding="utf-8").strip()
    playwright, instance = browser()
    page = instance.new_page()
    page.goto(project_url)
    body = page.locator("main").inner_text()
    for expected in (
        "Taller Horizonte",
        "Revisar los datos disponibles",
        "Longitud del borde A",
        "Supuesto",
        "Pendiente",
        "Sin valor",
        "synthetic_roof_note.txt",
        "Asistente apagado",
    ):
        assert expected in body, f"Missing after restart: {expected}"
    assert "cubierta para un" in page.get_by_label("Objetivo").input_value()
    assert "Inventariar dimensiones" in page.get_by_label("Alcance").input_value()
    assert "Sin dimensionamiento" in page.get_by_label("Exclusiones").input_value()

    with page.expect_download() as pending_download:
        page.get_by_role("link", name="synthetic_roof_note.txt").click()
    download = pending_download.value
    assert download.suggested_filename == "synthetic_roof_note.txt"
    downloaded = download.path()
    assert downloaded is not None and Path(downloaded).read_bytes() == FIXTURE.read_bytes()

    page.goto(base_url)
    page.get_by_label("Nombre del proyecto").fill("Proyecto sintético independiente")
    page.get_by_role("button", name="Crear espacio").click()
    other_body = page.locator("main").inner_text()
    assert "Longitud del borde A" not in other_body
    assert "synthetic_roof_note.txt" not in other_body
    page.set_viewport_size({"width": 390, "height": 844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    instance.close()
    playwright.stop()
    print(
        "PASS: restart recovered project, plan, states, blank pending value and exact attachment bytes"
    )
    print("PASS: assistant remained off and second project contained no first-project data")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in {"create", "verify"}:
        raise SystemExit(
            "Usage: python tests/browser_acceptance.py create|verify http://127.0.0.1:5000"
        )
    if sys.argv[1] == "create":
        create(sys.argv[2])
    else:
        verify_after_restart(sys.argv[2])
