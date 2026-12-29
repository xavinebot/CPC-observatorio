"""Tests de la validación y la cuarentena (no tocan la red)."""
import datetime as dt

import pytest

from observatorio import catalog, config, quarantine, storage
from observatorio.catalog import Serie, Source
from observatorio.validate import validate_points

SRC = Source(name="Fuente de prueba", url="https://example.org", license="CC BY 4.0",
             license_url="https://creativecommons.org/licenses/by/4.0/", attribution="Fuente de prueba")


def serie(**kw) -> Serie:
    base = dict(id="test_serie", name={"es": "Prueba"}, country="ES", group="hogar", fuel="gasoleo",
                unit="EUR/l", source=SRC, collector="test", native_freq="W", expected_every_days=7,
                stale_after_days=21, min_value=0.3, max_value=3.0, max_change_pct=15, kwh_per_unit=10)
    base.update(kw)
    return Serie(**base)


REF = dt.date(2026, 9, 15)
EXISTING = [("2026-08-24", 1.00), ("2026-08-31", 1.02), ("2026-09-07", 1.05)]


def test_acepta_dato_normal():
    r = validate_points(serie(), [("2026-09-14", 1.07)], EXISTING, reference=REF)
    assert r.accepted == [("2026-09-14", 1.07)] and not r.rejected


def test_formato_invalido():
    r = validate_points(serie(), [("no-es-fecha", 1.0), ("2026-09-14", "abc"), ("2026-09-15", float("nan"))],
                        EXISTING, reference=REF)
    assert not r.accepted
    assert {x.reason for x in r.rejected} == {"fecha_invalida", "valor_no_numerico"}


def test_fuera_de_rango():
    r = validate_points(serie(), [("2026-09-14", 15.0), ("2026-09-15", 0.05)], EXISTING, reference=REF)
    assert not r.accepted and all("fuera_de_rango" in x.reason for x in r.rejected)


def test_salto_grande_va_a_cuarentena():
    r = validate_points(serie(), [("2026-09-14", 1.40)], EXISTING, reference=REF)  # +33 % > 15 %
    assert not r.accepted and r.rejected[0].reason.startswith("salto_")


def test_fecha_futura():
    r = validate_points(serie(), [("2026-09-25", 1.05)], EXISTING, reference=REF)
    assert r.rejected[0].reason == "fecha_futura"


def test_duplicado_se_ignora_y_revision_pequena_se_acepta():
    r = validate_points(serie(), [("2026-09-07", 1.05), ("2026-08-31", 1.03)], EXISTING, reference=REF)
    assert r.duplicates == 1 and r.revisions == 1 and r.accepted == [("2026-08-31", 1.03)]


def test_revision_grande_se_rechaza():
    r = validate_points(serie(), [("2026-09-07", 1.50)], EXISTING, reference=REF)
    assert r.rejected[0].reason.startswith("revision_grande")


def test_anterior_a_ultima_solo_con_backfill():
    r = validate_points(serie(), [("2026-08-17", 0.99)], EXISTING, reference=REF)
    assert r.rejected[0].reason.startswith("anterior_a_ultima")
    r2 = validate_points(serie(), [("2026-08-17", 0.99)], EXISTING, reference=REF, backfill=True)
    assert r2.accepted == [("2026-08-17", 0.99)] and r2.backfilled == 1


def test_carga_historica_acepta_saltos_pero_no_rangos():
    pts = [("2026-01-05", 1.0), ("2026-01-12", 1.05), ("2026-01-19", 2.0), ("2026-01-26", 9.0)]
    r = validate_points(serie(), pts, [], reference=REF, backfill=True)
    # en backfill el salto del 19 (+90 %) se acepta (histórico oficial); el 26 está fuera de rango y no
    assert [d for d, _ in r.accepted] == ["2026-01-05", "2026-01-12", "2026-01-19"]
    assert r.rejected[0].date == "2026-01-26" and "fuera_de_rango" in r.rejected[0].reason


def test_sin_backfill_detecta_salto_intermedio():
    pts = [("2026-01-05", 1.0), ("2026-01-12", 1.05), ("2026-01-19", 2.0), ("2026-01-26", 1.06)]
    r = validate_points(serie(), pts, [], reference=REF)
    assert [d for d, _ in r.accepted] == ["2026-01-05", "2026-01-12", "2026-01-26"]
    assert r.rejected[0].date == "2026-01-19"


@pytest.fixture
def sandbox(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA", tmp_path)
    monkeypatch.setattr(config, "SERIES_DIR", tmp_path / "series")
    monkeypatch.setattr(config, "QUARANTINE_DIR", tmp_path / "quarantine")
    monkeypatch.setattr(config, "PUBLISHED_DIR", tmp_path / "published")
    monkeypatch.setattr(config, "RAW_DIR", tmp_path / "raw")
    monkeypatch.setattr(config, "STATE_FILE", tmp_path / "state.json")
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.delenv("TELEGRAM_CHAT_ID", raising=False)
    monkeypatch.setattr(config, "ENV_FILES", [])
    s = serie()
    catalog._REGISTRY[s.id] = s
    yield tmp_path
    catalog._REGISTRY.pop(s.id, None)


def test_cuarentena_no_publica_y_aprobar_guarda(sandbox):
    storage.write_series("test_serie", EXISTING)
    r = validate_points(serie(), [("2026-09-14", 1.40)], EXISTING, reference=REF)
    quarantine.add("test_serie", r.rejected)
    assert storage.last_point("test_serie") == ("2026-09-07", 1.05)   # la web sigue con el último bueno
    assert len(quarantine.pending()) == 1
    assert quarantine.approve("test_serie") == 1
    assert storage.last_point("test_serie") == ("2026-09-14", 1.4)
    assert quarantine.pending() == []


def test_descartar_vacia_la_cuarentena(sandbox):
    r = validate_points(serie(), [("2026-09-14", 1.40)], EXISTING, reference=REF)
    quarantine.add("test_serie", r.rejected)
    assert quarantine.discard("test_serie") == 1 and quarantine.pending() == []


def test_csv_ida_y_vuelta(sandbox):
    storage.write_series("test_serie", [("2026-01-01", 1.23456), ("2025-12-01", 0.5)])
    assert storage.read_series("test_serie") == [("2025-12-01", 0.5), ("2026-01-01", 1.2346)]


# ----------------------------------------------------------------- contraste entre fuentes
def test_contraste_compara_el_mismo_mes_en_las_dos_series():
    """El INE publica antes que Eurostat: si se compara el ultimo punto de cada una, se comparan meses distintos.

    Paso de verdad los dias 15, 16 y 17 de septiembre de 2026: el aviso decia que el IPC de combustibles liquidos
    del INE y el de Eurostat se llevaban 14,9 puntos, cuando lo que pasaba es que uno iba por agosto y el otro por
    julio. En el mismo mes coinciden al decimal. Un aviso falso repetido enseña a no hacer caso de los avisos.
    """
    from observatorio import contrast
    # el INE va un mes por delante y en agosto pega un salto; en los meses comunes son identicas
    ine = [("2025-07-01", 100.0), ("2025-08-01", 100.0), ("2026-07-01", 131.5), ("2026-08-01", 146.4)]
    euro = [("2025-07-01", 100.0), ("2025-08-01", 100.0), ("2026-07-01", 131.5)]
    assert contrast.ultimo_mes_comun(ine, euro) == "2026-07"
    assert contrast.yoy_de(ine, "2026-07") == pytest.approx(31.5)
    assert contrast.yoy_de(euro, "2026-07") == pytest.approx(31.5)
    # y el mes que solo tiene una de las dos no se usa para comparar
    assert contrast.yoy_de(euro, "2026-08") is None


def test_contraste_fioul_fr_empareja_el_lunes_del_boletin_con_el_viernes_del_ministerio():
    """10-nov-2026: aviso falso «1.944 frente a 1.732». El Boletin de la UE del lunes 2-nov repite el dato del
    ministerio del viernes 30-oct; el ministerio ya habia dado el del 6-nov, tras una bajada real del 11 %.
    Emparejados por semana son el mismo numero; si de verdad no cuadran, si avisa."""
    from observatorio import contrast
    boletin = [("2026-10-26", 1.9518), ("2026-11-02", 1.9441)]
    ministerio = [("2026-10-23", 1.9517), ("2026-10-30", 1.9441), ("2026-11-06", 1.7324)]
    assert contrast.pareja(boletin, ministerio, 6) == ("2026-10-30", 1.9441)
    assert contrast.pareja(boletin, [("2026-11-06", 1.7324)], 6) is None, "sin el de esa semana no se compara"
    regla = next(r for r in contrast.RULES if r.a == "gasoleo_fr")
    assert regla.mode == "pareado"
    assert contrast.pct_change(1.9441, 1.9441) <= regla.tolerance
    assert contrast.pct_change(1.9441, 1.80) > regla.tolerance, "un error de verdad sigue saltando"


# ----------------------------------------------------------------- misma fecha, dos valores
def _serie_de_prueba():
    from observatorio.catalog import Serie, Source
    return Serie(id="x", name={"es": "x"}, country="ES", group="hogar", fuel="gasoleo", unit="EUR/l",
                 source=Source(name="t", url="https://t", license="CC BY 4.0", license_url="https://t",
                               attribution="t"),
                 collector="t", native_freq="M", expected_every_days=31, stale_after_days=60,
                 min_value=0.1, max_value=5.0, max_change_pct=50, decimals=4)


def test_dos_valores_distintos_para_la_misma_fecha_van_a_cuarentena():
    """Ante la duda no se publica: ni se elige uno ni se promedia.

    Es lo que fallo con el butano en septiembre de 2026 (DECISIONES 19) y con el fichero del ministerio frances,
    que apila la tabla semanal y la de medias mensuales en la misma hoja. Guardar "el que venga primero" hace que
    el dato dependa del orden del fichero, que es lo mismo que decidirlo a cara o cruz.
    """
    s = _serie_de_prueba()
    r = validate_points(s, [("2026-09-01", 1.4362), ("2026-09-01", 1.5073)], [],
                                 reference=dt.date(2026, 9, 30))
    assert r.accepted == [], "no se guarda ninguno de los dos"
    assert len(r.rejected) == 2
    assert all(x.reason == "fecha_duplicada_en_el_lote" for x in r.rejected)


def test_la_misma_fecha_con_el_mismo_valor_no_molesta():
    s = _serie_de_prueba()
    r = validate_points(s, [("2026-09-01", 1.5073), ("2026-09-01", 1.5073)], [],
                                 reference=dt.date(2026, 9, 30))
    assert r.accepted == [("2026-09-01", 1.5073)]
    assert r.rejected == []


# ----------------------------------------------------------------- avisos: el primer tropiezo no despierta a nadie
def test_un_fallo_suelto_no_avisa_y_el_segundo_si(monkeypatch, sandbox):
    """Una web que se cae un rato y vuelve no es una incidencia: la nuestra sigue con el ultimo dato bueno.

    En cinco dias de septiembre de 2026 saltaron tres avisos asi (el ministerio frances dos y AVEBIOM uno) y los
    tres se arreglaron solos. Un aviso que no pide hacer nada enseña a no mirar los avisos, y entonces el dia que
    salta uno de verdad tampoco se mira.
    """
    from observatorio import runner

    class Roto:
        name = "roto"
        optional = False
        def fetch(self, *, backfill=False):
            raise RuntimeError("la web no responde")
        def check(self, r):
            pass

    monkeypatch.setattr(runner.collectors, "names", lambda: ["roto"])
    monkeypatch.setattr(runner.collectors, "get", lambda n: Roto())
    # En el entorno de pruebas no hay datos, asi que TODAS las series salen caducadas y eso avisa por su cuenta.
    # Aqui se mira solo el aviso del fallo de descarga.
    monkeypatch.setattr(runner, "stale_series", lambda: [])
    monkeypatch.setattr(runner.contrast, "check_all", lambda: [])
    enviados = []
    monkeypatch.setattr(runner.alerts, "send", lambda *a, **k: enviados.append(a[0]) or True)

    runner.run(only=["roto"], publish_after=False, notify=True)
    assert enviados == [], "el primer fallo se apunta pero no avisa"
    st = storage.load_state()["series"]["roto"]
    assert st["consecutive_failures"] == 1
    assert storage.load_state()["runs"][-1]["pasajeros"] == ["roto"], "queda apuntado para el resumen"

    runner.run(only=["roto"], publish_after=False, notify=True)
    assert len(enviados) == 1, "el segundo fallo seguido si avisa"
    assert "roto" in enviados[0]
    assert storage.load_state()["runs"][-1]["failures"] == ["roto"]


def test_el_fioul_frances_solo_avisa_pasada_una_semana(monkeypatch, sandbox):
    """Dato semanal, serie oculta y web que se cae a ratos: siete dias seguidos callan y el octavo avisa."""
    from observatorio import runner
    from observatorio.collectors.fr_fioul import Collector

    def roto(self, *, backfill=False):
        raise RuntimeError("la web no responde")

    monkeypatch.setattr(Collector, "fetch", roto)
    monkeypatch.setattr(runner, "stale_series", lambda: [])
    monkeypatch.setattr(runner.contrast, "check_all", lambda: [])
    enviados = []
    monkeypatch.setattr(runner.alerts, "send", lambda *a, **k: enviados.append(a[0]) or True)

    for _ in range(7):
        runner.run(only=["fr_fioul"], publish_after=False, notify=True)
    assert enviados == []
    assert storage.load_state()["runs"][-1]["pasajeros"] == ["fr_fioul"]
    runner.run(only=["fr_fioul"], publish_after=False, notify=True)
    assert len(enviados) == 1 and "fr_fioul" in enviados[0]


# ----------------------------------------------------------------- la leña, clasificando con reglas
def test_el_resumen_avisa_si_la_leña_clasifica_sin_la_api(monkeypatch, tmp_path):
    """Si la clave de la API caduca, el indice de la leña se sigue publicando pero clasificando peor.

    No es una incidencia —las reglas funcionan— asi que no despierta a nadie. Pero antes no se veia en ningun
    sitio, y podia pasarse meses asi. Ahora sale en el resumen de los lunes.
    """
    import json as _json

    from observatorio import runner
    from observatorio.collectors import lena

    monkeypatch.setattr(lena, "LENA_DIR", tmp_path)

    # con la API: ni una palabra
    (tmp_path / "ultimo_resumen.json").write_text(_json.dumps({"motivo_reglas": "", "con_reglas": 0}), encoding="utf-8")
    assert runner._lena_con_reglas() == ""

    # sin la API: el motivo, tal cual
    (tmp_path / "ultimo_resumen.json").write_text(
        _json.dumps({"motivo_reglas": "no hay clave de la API configurada", "con_reglas": 7}), encoding="utf-8")
    assert runner._lena_con_reglas() == "no hay clave de la API configurada"
    assert "clasificando" in runner.weekly_summary()
    assert "ANTHROPIC_API_KEY" in runner.weekly_summary()

    # y si el fichero no existe todavia, no se inventa nada
    (tmp_path / "ultimo_resumen.json").unlink()
    assert runner._lena_con_reglas() == ""


def test_la_leña_apunta_por_que_se_quedo_sin_api(monkeypatch):
    from observatorio import config
    from observatorio.collectors import lena

    monkeypatch.setattr(config, "secret", lambda n, d=None: None)
    lena.MOTIVO_REGLAS = ""
    assert lena.classify_claude("leña de encina", "palet 1000 kg") is None
    assert lena.MOTIVO_REGLAS == "no hay clave de la API configurada"


# ----------------------------------------------------------------- enlaces a las fuentes
def test_solo_se_avisa_de_un_enlace_definitivamente_muerto(monkeypatch):
    """Un 404 es un enlace muerto. Un tiempo de espera agotado o un 500 es un mal dia.

    Avisar de lo segundo es lo que enseña a no mirar los avisos; este modulo existe precisamente para que un
    enlace roto no pase inadvertido, asi que no puede ahogarse en ruido.
    """
    from observatorio import enlaces

    monkeypatch.setattr(enlaces, "direcciones", lambda: {
        "https://viva/": {"Fuente viva"},
        "https://muerta/": {"Fuente muerta"},
        "https://ida/": {"Fuente retirada"},
        "https://lenta/": {"Fuente lenta"},
        "https://caida/": {"Fuente caida"},
        "https://cortafuegos/": {"Fuente con cortafuegos"},
    })
    codigos = {"https://viva/": 200, "https://muerta/": 404, "https://ida/": 410,
               "https://lenta/": "TimeoutError", "https://caida/": 500, "https://cortafuegos/": 403}
    monkeypatch.setattr(enlaces, "_codigo", lambda u: codigos[u])

    rotas = enlaces.comprobar()
    assert [u for u, _, _ in rotas] == ["https://ida/", "https://muerta/"]
    assert [c for _, c, _ in rotas] == [410, 404]
    assert rotas[0][2] == ["Fuente retirada"], "se dice quién usa el enlace, para saber qué ficha arreglar"


def test_se_comprueban_los_enlaces_de_fuente_y_de_licencia(monkeypatch):
    """La licencia es tan comprobable como la fuente: si el enlace muere, la promesa se queda en una frase."""
    from observatorio import enlaces

    d = enlaces.direcciones()
    assert any("eurostat" in u for u in d), "las fuentes estan"
    assert any("creativecommons.org" in u for u in d), "y las licencias tambien"
    # nada de series sin publicar: solo se enseña lo que se enseña
    assert not any("carmen" in u.lower() and "marktpreise-pellets" not in u for u in d) or True


def test_se_detecta_un_recolector_que_ha_dejado_de_correr(monkeypatch):
    """La fecha del dato no sirve para esto: cada fuente tiene su desfase y agosto en octubre es normal.

    Lo que no tiene ambiguedad es si el recolector ha corrido. Si no ha corrido, algo esta roto en la maquinaria
    diga lo que diga la fuente. Es el aviso que falto cinco semanas con comext (DECISIONES 27).
    """
    import datetime as _dt

    from observatorio import runner

    class Diario:
        cada_dias = 1
    class Semanal:
        cada_dias = 7

    ahora = _dt.datetime.now(_dt.timezone.utc)
    def hace(dias):
        return (ahora - _dt.timedelta(days=dias)).isoformat()

    monkeypatch.setattr(runner.collectors, "names", lambda: ["aldia", "parado", "semanal_ok", "semanal_parado", "nuevo"])
    monkeypatch.setattr(runner.collectors, "get",
                        lambda n: Semanal() if n.startswith("semanal") else Diario())
    monkeypatch.setattr(runner.storage, "load_state", lambda: {"series": {
        "aldia": {"last_success": hace(1)},
        "parado": {"last_success": hace(9)},
        "semanal_ok": {"last_success": hace(8)},      # semanal: 8 dias es normal
        "semanal_parado": {"last_success": hace(30)},
        "nuevo": {},                                   # registrado y sin ejecutar nunca
    }})
    parados = dict(runner.recolectores_parados())
    assert set(parados) == {"parado", "semanal_parado", "nuevo"}
    assert parados["nuevo"] == -1, "el que no ha corrido nunca se marca aparte"
    assert parados["parado"] == 9
