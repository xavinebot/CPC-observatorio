"""Definiciones de todas las series (ver FUENTES.md para el porqué de cada fuente y su licencia).

Convención de ids: <concepto>_<pais en minúsculas>. Unidades: EUR/l, EUR/kg, EUR/kWh, índice.
"""
from .catalog import Serie, Source, register

COUNTRIES = ["ES", "FR", "IT", "DE", "PT", "AT"]


def N(es, fr, it, de, pt):
    return {"es": es, "fr": fr, "it": it, "de": de, "pt": pt}


# ----------------------------------------------------------------------------- fuentes
SRC_WOB = Source(
    # El nombre es el oficial y nada más: aparece en las cinco páginas y el paréntesis que llevaba antes
    # ("datos comunicados por los Estados miembros; España: MITECO") era una explicación en español que se colaba
    # sin traducir en la francesa, la italiana, la alemana y la portuguesa. Eso se cuenta en FUENTES.md.
    name="Comisión Europea, Weekly Oil Bulletin",
    url="https://energy.ec.europa.eu/data-and-analysis/weekly-oil-bulletin_en",
    license=N("CC BY 4.0 (Decisión 2011/833/UE)", "CC BY 4.0 (décision 2011/833/UE)", "CC BY 4.0 (decisione 2011/833/UE)", "CC BY 4.0 (Beschluss 2011/833/EU)", "CC BY 4.0 (Decisão 2011/833/UE)"), license_url="https://commission.europa.eu/legal-notice_en",
    attribution="Fuente: Comisión Europea, Weekly Oil Bulletin")
# La CNMC publica el GLP envasado y el canalizado como dos conjuntos distintos, con su propia página y su propio
# periodo. Cada serie enlaza al suyo: enviar al lector a la sección entera y que busque cuál de los dos es el que
# mira no es citar la fuente, es dejarle el trabajo a medias. Comprobado el 12 de octubre de 2026: la página del
# envasado dice «Ene 1994 - Oct 2026» y la del canalizado «Ene 2006 - Sep 2026», que son exactamente las dos series.
_CNMC = dict(name="CNMC Data (Comisión Nacional de los Mercados y la Competencia)",
             license="CC BY-SA 4.0", license_url="https://data.cnmc.es/condiciones-de-uso",
             attribution="Fuente: CNMC Data, licencia CC BY-SA 4.0")
_CNMC_BASE = "https://data.cnmc.es/energia/estadistica-precios-regulados-glp/conjuntos-de-datos/"
SRC_CNMC_ENVASADO = Source(url=_CNMC_BASE + "estadistica-glp-precio-glp-envasado", **_CNMC)
SRC_CNMC_CANALIZADO = Source(url=_CNMC_BASE + "estadistica-glp-precio-glp-canalizado", **_CNMC)
SRC_EUROSTAT = Source(
    name="Eurostat", url="https://ec.europa.eu/eurostat",
    license="CC BY 4.0", license_url="https://ec.europa.eu/eurostat/web/main/help/copyright-notice",
    attribution="Fuente: Eurostat")
SRC_REE = Source(
    name="Red Eléctrica (REData)", url="https://www.ree.es/es/datos/apidatos",
    license=N("Uso informativo citando fuente y fecha; sin redistribución del dato en bruto", "Usage informatif en citant la source et la date ; sans redistribution des données brutes", "Uso informativo citando fonte e data; senza ridistribuzione del dato grezzo", "Informative Nutzung mit Angabe von Quelle und Datum; keine Weitergabe der Rohdaten", "Uso informativo citando fonte e data; sem redistribuição dos dados em bruto"),
    license_url="https://www.ree.es/es/aviso-legal", attribution="Fuente: Red Eléctrica (REData)")
SRC_INE = Source(
    name="INE (Instituto Nacional de Estadística)", url="https://www.ine.es",
    license=N("Reutilización libre citando la fuente (aviso legal INE)", "Réutilisation libre en citant la source (mentions légales de l'INE)", "Riutilizzo libero citando la fonte (note legali dell'INE)", "Freie Weiterverwendung mit Quellenangabe (Impressum des INE)", "Reutilização livre citando a fonte (aviso legal do INE)"),
    license_url="https://www.ine.es/ss/Satellite?L=es_ES&c=Page&cid=1254735849170&p=1254735849170&pagename=Ayuda%2FINELayout",
    attribution="Elaboración propia con datos extraídos del sitio web del INE: www.ine.es")
SRC_WB = Source(
    name="World Bank Commodity Price Data (The Pink Sheet)",
    url="https://www.worldbank.org/en/research/commodity-markets",
    license="CC BY 4.0", license_url="https://datacatalog.worldbank.org/search/dataset/0038238",
    attribution="Fuente: World Bank Commodity Price Data (The Pink Sheet)")
SRC_AVEBIOM = Source(
    name="AVEBIOM, Índice de Precios de Biocombustibles Sólidos (IPB)",
    url="https://avebiom.org/actividades/indice-de-precios-biocombustibles-solidos/",
    license=N("Autorizado por AVEBIOM: citando la fuente con enlace y sin modificar los datos", "Autorisé par AVEBIOM : en citant la source avec un lien et sans modifier les données", "Autorizzato da AVEBIOM: citando la fonte con collegamento e senza modificare i dati", "Genehmigt von AVEBIOM: mit Quellenangabe und Link, ohne die Daten zu verändern", "Autorizado pela AVEBIOM: citando a fonte com ligação e sem modificar os dados"),
    license_url="https://avebiom.org/actividades/indice-de-precios-biocombustibles-solidos/",
    attribution="Fuente: AVEBIOM, Índice de Precios de Biocombustibles Sólidos")
SRC_LENA = Source(
    name="Observatorio de precios de cristalesparachimeneas.es (elaboración propia a partir de precios públicos de tiendas online)",
    url="https://cristalesparachimeneas.es/",
    license=N("CC BY 4.0 (índice agregado de elaboración propia)", "CC BY 4.0 (indice agrégé de production propre)", "CC BY 4.0 (indice aggregato di elaborazione propria)", "CC BY 4.0 (eigener aggregierter Index)", "CC BY 4.0 (índice agregado de elaboração própria)"), license_url="https://creativecommons.org/licenses/by/4.0/",
    attribution="Fuente: Observatorio de precios de calefacción, cristalesparachimeneas.es")


# ----------------------------------------------------------------------------- gasóleo de calefacción (WOB)
for cc in COUNTRIES:
    c = cc.lower()
    register(Serie(
        id=f"gasoleo_{c}",
        name=N("Gasóleo de calefacción, con impuestos", "Fioul domestique, taxes comprises",
               "Gasolio da riscaldamento, tasse incluse", "Heizöl, inkl. Steuern", "Gasóleo de aquecimento, com impostos"),
        country=cc, group="hogar", fuel="gasoleo", unit="EUR/l", source=SRC_WOB, collector="wob",
        native_freq="W", expected_every_days=7, stale_after_days=28, min_value=0.2, max_value=4.0,
        max_change_pct=30, kwh_per_unit=10.0, decimals=4, taxes_included=True,
        notes="Precio medio nacional de entregas de 2.000-5.000 litros a domicilio (canal de reparto), en €/litro."))
    register(Serie(
        id=f"gasoleo_sin_imp_{c}",
        name=N("Gasóleo de calefacción, sin impuestos", "Fioul domestique, hors taxes",
               "Gasolio da riscaldamento, senza tasse", "Heizöl, ohne Steuern", "Gasóleo de aquecimento, sem impostos"),
        country=cc, group="hogar", fuel="gasoleo", unit="EUR/l", source=SRC_WOB, collector="wob",
        native_freq="W", expected_every_days=7, stale_after_days=28, min_value=0.1, max_value=4.0,
        max_change_pct=30, kwh_per_unit=10.0, decimals=4, taxes_included=False,
        notes="Mismo dato sin IVA ni impuestos especiales: muestra el efecto de la fiscalidad."))

# ----------------------------------------------------------------------------- butano y propano (CNMC)
register(Serie(
    id="butano_es",
    name=N("Bombona de butano (8-20 kg), precio regulado con impuestos", "Bouteille de butane (8-20 kg), prix réglementé TTC",
           "Bombola di butano (8-20 kg), prezzo regolato tasse incluse", "Butangasflasche (8-20 kg), regulierter Preis inkl. Steuern",
           "Botija de butano (8-20 kg), preço regulado com impostos"),
    country="ES", group="hogar", fuel="butano", unit="EUR/kg", source=SRC_CNMC_ENVASADO, collector="cnmc_glp",
    native_freq="M", expected_every_days=31, stale_after_days=75, min_value=0.2, max_value=5.0,
    max_change_pct=25, kwh_per_unit=12.7, decimals=4, taxes_included=True,
    notes="Precio máximo de venta al público en €/kg; la bombona de 12,5 kg = valor × 12,5. Se revisa cada dos meses, y algunos meses cambia también a mitad de mes: cada mes lleva aquí el último precio que entró en vigor."))
register(Serie(
    id="propano_canalizado_es",
    name=N("Propano canalizado, término variable (antes de impuestos)", "Propane en réseau, terme variable (hors taxes)",
           "Propano canalizzato, quota variabile (prima delle imposte)", "Leitungsgebundenes Propan, Arbeitspreis (vor Steuern)",
           "Propano canalizado, termo variável (antes de impostos)"),
    country="ES", group="hogar", fuel="propano", unit="EUR/kg", source=SRC_CNMC_CANALIZADO, collector="cnmc_glp",
    native_freq="M", expected_every_days=31, stale_after_days=75, min_value=0.2, max_value=5.0,
    max_change_pct=25, kwh_per_unit=12.8, decimals=4, taxes_included=False,
    notes="Precio regulado del GLP por canalización a consumidor final, sin impuestos ni término fijo. Se revisa cada mes."))

# ----------------------------------------------------------------------------- electricidad y gas hogares (Eurostat)
for cc in COUNTRIES:
    c = cc.lower()
    register(Serie(
        id=f"electricidad_{c}",
        name=N("Electricidad para hogares, todo incluido (2.500-5.000 kWh/año)", "Électricité résidentielle, toutes taxes comprises (2 500-5 000 kWh/an)",
               "Elettricità per le famiglie, tutto incluso (2.500-5.000 kWh/anno)", "Haushaltsstrom, alle Steuern inkl. (2.500-5.000 kWh/Jahr)",
               "Eletricidade doméstica, tudo incluído (2.500-5.000 kWh/ano)"),
        country=cc, group="hogar", fuel="electricidad", unit="EUR/kWh", source=SRC_EUROSTAT, collector="eurostat_nrg",
        native_freq="S", expected_every_days=183, stale_after_days=520, min_value=0.03, max_value=1.0,
        max_change_pct=40, kwh_per_unit=1.0, decimals=4, taxes_included=True,
        notes="Precio medio pagado por un hogar tipo (banda DC), con energía, peajes, cargos e impuestos. Eurostat nrg_pc_204."))
    register(Serie(
        id=f"gas_{c}",
        name=N("Gas natural para hogares, todo incluido (20-200 GJ/año)", "Gaz naturel résidentiel, toutes taxes comprises (20-200 GJ/an)",
               "Gas naturale per le famiglie, tutto incluso (20-200 GJ/anno)", "Haushaltsgas, alle Steuern inkl. (20-200 GJ/Jahr)",
               "Gás natural doméstico, tudo incluído (20-200 GJ/ano)"),
        country=cc, group="hogar", fuel="gas", unit="EUR/kWh", source=SRC_EUROSTAT, collector="eurostat_nrg",
        native_freq="S", expected_every_days=183, stale_after_days=520, min_value=0.01, max_value=0.6,
        max_change_pct=60, kwh_per_unit=1.0, decimals=4, taxes_included=True,
        notes="Precio medio pagado por un hogar con calefacción de gas (banda D2), con todos los impuestos. Eurostat nrg_pc_202."))

# ----------------------------------------------------------------------------- IPC energía (Eurostat HICP)
HICP = {
    "electricidad": (N("Índice de precios: electricidad", "Indice des prix : électricité", "Indice dei prezzi: elettricità", "Preisindex: Strom", "Índice de preços: eletricidade"), "electricidad"),
    "gas": (N("Índice de precios: gas", "Indice des prix : gaz", "Indice dei prezzi: gas", "Preisindex: Gas", "Índice de preços: gás"), "gas"),
    "comb_liquidos": (N("Índice de precios: combustibles líquidos (gasóleo)", "Indice des prix : combustibles liquides (fioul)", "Indice dei prezzi: combustibili liquidi (gasolio)", "Preisindex: flüssige Brennstoffe (Heizöl)", "Índice de preços: combustíveis líquidos (gasóleo)"), "gasoleo"),
    "comb_solidos": (N("Índice de precios: combustibles sólidos (leña, pellet, carbón)", "Indice des prix : combustibles solides (bois, granulés, charbon)", "Indice dei prezzi: combustibili solidi (legna, pellet, carbone)", "Preisindex: feste Brennstoffe (Holz, Pellets, Kohle)", "Índice de preços: combustíveis sólidos (lenha, pellets, carvão)"), "lena"),
    "lena_pellet": (N("Índice de precios: leña y pellet", "Indice des prix : bois de chauffage et granulés", "Indice dei prezzi: legna e pellet", "Preisindex: Brennholz und Pellets", "Índice de preços: lenha e pellets"), "pellet"),
}
for cc in COUNTRIES:
    for key, (name, fuel) in HICP.items():
        if cc == "ES" and key in ("comb_solidos", "lena_pellet"):
            continue  # el INE no publica esa subclase en el IPCA armonizado
        register(Serie(
            id=f"hicp_{key}_{cc.lower()}", name=name, country=cc, group="hogar_indice", fuel=fuel,
            unit="índice 2015=100", source=SRC_EUROSTAT, collector="eurostat_hicp",
            native_freq="M", expected_every_days=31, stale_after_days=100, min_value=10, max_value=1000,
            max_change_pct=40, kwh_per_unit=None, decimals=2, taxes_included=True,
            notes="Índice armonizado de precios de consumo (HICP), 2015=100. Mide cuánto ha subido, no cuánto cuesta. Eurostat prc_hicp_minr."))

# ----------------------------------------------------------------------------- electricidad viva (REData)
register(Serie(
    id="pvpc_es",
    name=N("PVPC, término de energía (media diaria, sin impuestos ni potencia)", "PVPC, terme énergie (moyenne journalière, hors taxes et abonnement)",
           "PVPC, quota energia (media giornaliera, senza imposte né potenza)", "PVPC, Energiepreis (Tagesmittel, ohne Steuern und Leistungspreis)",
           "PVPC, termo de energia (média diária, sem impostos nem potência)"),
    country="ES", group="hogar", fuel="electricidad", unit="EUR/kWh", source=SRC_REE, collector="ree",
    native_freq="D", expected_every_days=1, stale_after_days=7, min_value=0.0, max_value=1.5,
    max_change_pct=1000, kwh_per_unit=1.0, decimals=5, taxes_included=False, redistributable=False,
    notes="Tarifa regulada 2.0TD, término de facturación de energía activa: incluye energía, peajes y cargos de energía; no incluye potencia, impuestos ni alquiler de contador."))
register(Serie(
    id="spot_es",
    name=N("Mercado mayorista diario (OMIE), media diaria", "Marché de gros journalier (OMIE), moyenne journalière",
           "Mercato all'ingrosso giornaliero (OMIE), media giornaliera", "Großhandels-Spotmarkt (OMIE), Tagesmittel",
           "Mercado grossista diário (OMIE), média diária"),
    country="ES", group="hogar", fuel="electricidad", unit="EUR/kWh", source=SRC_REE, collector="ree",
    native_freq="D", expected_every_days=1, stale_after_days=7, min_value=-0.1, max_value=1.5,
    max_change_pct=100000, kwh_per_unit=1.0, decimals=5, taxes_included=False, redistributable=False,
    notes="Precio marginal del mercado diario ibérico (España). Solo energía, sin peajes ni impuestos."))

# ----------------------------------------------------------------------------- IPC INE (contraste + hogar_indice ES)
INE_IPC = {
    "ipc_electricidad_es": ("IPC291483", N("IPC electricidad (INE)", "IPC électricité (INE)", "IPC elettricità (INE)", "VPI Strom (INE)", "IPC eletricidade (INE)"), "electricidad"),
    "ipc_gas_es": ("IPC291843", N("IPC gas natural (INE)", "IPC gaz naturel (INE)", "IPC gas naturale (INE)", "VPI Erdgas (INE)", "IPC gás natural (INE)"), "gas"),
    "ipc_comb_liquidos_es": ("IPC291487", N("IPC combustibles líquidos (INE)", "IPC combustibles liquides (INE)", "IPC combustibili liquidi (INE)", "VPI flüssige Brennstoffe (INE)", "IPC combustíveis líquidos (INE)"), "gasoleo"),
}
for sid, (code, name, fuel) in INE_IPC.items():
    register(Serie(
        id=sid, name=name, country="ES", group="hogar_indice", fuel=fuel, unit="índice 2021=100",
        source=SRC_INE, collector="ine_ipc", native_freq="M", expected_every_days=31, stale_after_days=100,
        min_value=10, max_value=1000, max_change_pct=40, decimals=3, taxes_included=True,
        notes=f"Índice de precios de consumo del INE, subclase ECOICOP, base 2021=100 (serie {code})."))

# ----------------------------------------------------------------------------- índices industriales (INE IPRI)
INE_IPRI = {
    "ipri_vidrio_plano_es": ("IPR37831", N("Precios industriales: fabricación de vidrio plano (CNAE 23.11)", "Prix à la production : verre plat (NACE 23.11)", "Prezzi alla produzione: vetro piano (NACE 23.11)", "Erzeugerpreise: Flachglas (NACE 23.11)", "Preços industriais: vidro plano (CAE 23.11)")),
    "ipri_vidrio_tecnico_es": ("IPR37827", N("Precios industriales: otro vidrio, incl. vidrio técnico (CNAE 23.19)", "Prix à la production : autres verres, dont verre technique (NACE 23.19)", "Prezzi alla produzione: altro vetro, incl. vetro tecnico (NACE 23.19)", "Erzeugerpreise: sonstiges Glas inkl. technisches Glas (NACE 23.19)", "Preços industriais: outro vidro, incl. vidro técnico (CAE 23.19)")),
    "ipri_vidrio_es": ("IPR37386", N("Precios industriales: vidrio y productos de vidrio (CNAE 23.1)", "Prix à la production : verre et articles en verre (NACE 23.1)", "Prezzi alla produzione: vetro e prodotti in vetro (NACE 23.1)", "Erzeugerpreise: Glas und Glaswaren (NACE 23.1)", "Preços industriais: vidro e produtos de vidro (CAE 23.1)")),
    "ipri_siderurgia_es": ("IPR37378", N("Precios industriales: siderurgia, hierro y acero (CNAE 24.1)", "Prix à la production : sidérurgie (NACE 24.1)", "Prezzi alla produzione: siderurgia (NACE 24.1)", "Erzeugerpreise: Eisen und Stahl (NACE 24.1)", "Preços industriais: siderurgia (CAE 24.1)")),
    "ipri_aparatos_domesticos_es": ("IPR37767", N("Precios industriales: aparatos domésticos no eléctricos, estufas y cocinas (CNAE 27.52)", "Prix à la production : appareils ménagers non électriques, poêles (NACE 27.52)", "Prezzi alla produzione: apparecchi domestici non elettrici, stufe (NACE 27.52)", "Erzeugerpreise: nichtelektrische Haushaltsgeräte, Öfen (NACE 27.52)", "Preços industriais: aparelhos domésticos não elétricos, salamandras (CAE 27.52)")),
    "ipri_radiadores_calderas_es": ("IPR37796", N("Precios industriales: radiadores y calderas de calefacción (CNAE 25.21)", "Prix à la production : radiateurs et chaudières (NACE 25.21)", "Prezzi alla produzione: radiatori e caldaie (NACE 25.21)", "Erzeugerpreise: Heizkörper und Heizkessel (NACE 25.21)", "Preços industriais: radiadores e caldeiras (CAE 25.21)")),
    "ipri_aislantes_refractarios_es": ("IPR37811", N("Precios industriales: otros minerales no metálicos, aislantes y refractarios (CNAE 23.99)", "Prix à la production : autres minéraux non métalliques, isolants (NACE 23.99)", "Prezzi alla produzione: altri minerali non metallici, isolanti (NACE 23.99)", "Erzeugerpreise: sonstige Mineralerzeugnisse, Dämmstoffe (NACE 23.99)", "Preços industriais: outros minerais não metálicos, isolantes (CAE 23.99)")),
}
# Los tres del vidrio cuentan lo que cuesta hacer el cristal; los otros cuatro, lo que cuesta fabricar el aparato.
IPRI_GRUPO = {"ipri_vidrio_plano_es": "vidrio", "ipri_vidrio_tecnico_es": "vidrio", "ipri_vidrio_es": "vidrio"}
for sid, (code, name) in INE_IPRI.items():
    register(Serie(
        id=sid, name=name, country="ES", group="industria", fuel="indice", unit="índice 2021=100",
        source=SRC_INE, collector="ine_ipri", native_freq="M", expected_every_days=31, stale_after_days=100,
        min_value=5, max_value=1000, max_change_pct=25, decimals=3,
        subgrupo=IPRI_GRUPO.get(sid, "chimenea"),
        notes=f"Índice de precios industriales del INE, mercado interior, base 2021=100 (serie {code})."))

# Eurostat STS (mismo concepto en otros países; y ES de Eurostat solo para contraste)
STS = [
    ("ipri_vidrio_es_eurostat", "ES", "C231", "vidrio", True),
    ("ipri_vidrio_fr", "FR", "C231", "vidrio", False),
    ("ipri_vidrio_it", "IT", "C231", "vidrio", False),
    ("ipri_vidrio_de", "DE", "C231", "vidrio", False),
    ("ipri_aparatos_domesticos_de", "DE", "C2752", "aparatos", False),
    ("ipri_aparatos_domesticos_it", "IT", "C2752", "aparatos", False),
    ("ipri_aparatos_domesticos_fr", "FR", "C275", "aparatos275", False),
    ("ipri_aparatos_domesticos_pt", "PT", "C275", "aparatos275", False),
    ("ipri_siderurgia_de", "DE", "C241", "siderurgia", False),
    ("ipri_siderurgia_it", "IT", "C241", "siderurgia", False),
    ("ipri_siderurgia_fr", "FR", "C241", "siderurgia", False),
]
STS_NAMES = {
    "vidrio": N("Precios industriales: vidrio y productos de vidrio (NACE C23.1)", "Prix à la production : verre et articles en verre (NACE C23.1)", "Prezzi alla produzione: vetro e prodotti in vetro (NACE C23.1)", "Erzeugerpreise: Glas und Glaswaren (NACE C23.1)", "Preços industriais: vidro e produtos de vidro (NACE C23.1)"),
    "aparatos": N("Precios industriales: aparatos domésticos no eléctricos, estufas (NACE C27.52)", "Prix à la production : appareils ménagers non électriques, poêles (NACE C27.52)", "Prezzi alla produzione: apparecchi domestici non elettrici, stufe (NACE C27.52)", "Erzeugerpreise: nichtelektrische Haushaltsgeräte, Öfen (NACE C27.52)", "Preços industriais: aparelhos domésticos não elétricos, salamandras (NACE C27.52)"),
    "aparatos275": N("Precios industriales: aparatos domésticos (NACE C27.5)", "Prix à la production : appareils ménagers (NACE C27.5)", "Prezzi alla produzione: apparecchi domestici (NACE C27.5)", "Erzeugerpreise: Haushaltsgeräte (NACE C27.5)", "Preços industriais: aparelhos domésticos (NACE C27.5)"),
    "siderurgia": N("Precios industriales: siderurgia, hierro y acero (NACE C24.1)", "Prix à la production : sidérurgie (NACE C24.1)", "Prezzi alla produzione: siderurgia (NACE C24.1)", "Erzeugerpreise: Eisen und Stahl (NACE C24.1)", "Preços industriais: siderurgia (NACE C24.1)"),
}
# Cada serie va a su familia natural (el vidrio con el vidrio, el acero y las estufas con lo que compra un
# fabricante). Que sea "de otro pais" ya no lo dice el catalogo: lo decide la pagina, porque la misma serie es
# propia en la pagina francesa y vecina en la española. La unica que nace siendo comparacion es la de España de
# Eurostat, que solo existe para poner a España en la misma escala que los demas.
STS_FAMILIA = {"vidrio": "vidrio", "aparatos": "chimenea", "aparatos275": "chimenea", "siderurgia": "chimenea"}
for sid, cc, nace, nk, hidden in STS:
    register(Serie(
        id=sid, name=STS_NAMES[nk], country=cc, group="industria", fuel="indice",
        unit="índice 2021=100", source=SRC_EUROSTAT, collector="eurostat_sts", native_freq="M",
        expected_every_days=31, stale_after_days=100, min_value=5, max_value=1000, max_change_pct=25,
        decimals=1, hidden=hidden, subgrupo=("paises" if hidden else STS_FAMILIA[nk]),
        notes=f"Índice de precios de producción industrial, mercado interior, 2021=100 (Eurostat sts_inppd_m, NACE {nace})."))

# ----------------------------------------------------------------------------- materias primas (Banco Mundial)
WB = {
    "gas_ttf_eu": ("Natural gas, Europe", "USD/mmbtu", N("Gas natural en Europa, precio mayorista (Banco Mundial; TTF desde 2015)", "Gaz naturel en Europe, prix de gros (Banque mondiale ; TTF depuis 2015)", "Gas naturale in Europa, prezzo all’ingrosso (Banca Mondiale; TTF dal 2015)", "Erdgas Europa, Großhandelspreis (Weltbank; TTF seit 2015)", "Gás natural na Europa, preço grossista (Banco Mundial; TTF desde 2015)")),
    "mineral_hierro": ("Iron ore, cfr spot", "USD/dmtu", N("Mineral de hierro (62 % Fe), precio spot", "Minerai de fer (62 % Fe), prix spot", "Minerale di ferro (62 % Fe), prezzo spot", "Eisenerz (62 % Fe), Spotpreis", "Minério de ferro (62 % Fe), preço spot")),
    "brent": ("Crude oil, Brent", "USD/bbl", N("Petróleo Brent", "Pétrole Brent", "Petrolio Brent", "Rohöl Brent", "Petróleo Brent")),
    "cobre": ("Copper", "USD/t", N("Cobre (LME)", "Cuivre (LME)", "Rame (LME)", "Kupfer (LME)", "Cobre (LME)")),
}
WB_RANGES = {"gas_ttf_eu": (0.1, 200), "mineral_hierro": (1, 1000), "brent": (0.5, 500), "cobre": (200, 50000)}
for sid, (col, unit, name) in WB.items():
    lo, hi = WB_RANGES[sid]
    register(Serie(
        id=sid, name=name, country="EU", group="industria", fuel="indice", unit=unit, source=SRC_WB,
        collector="worldbank", native_freq="M", expected_every_days=31, stale_after_days=70,
        min_value=lo, max_value=hi, max_change_pct=60, decimals=2,
        subgrupo="energia" if sid in ("gas_ttf_eu", "brent") else "chimenea",
        notes=f"Media mensual en dólares nominales (columna '{col}' del Pink Sheet). Va en dólares: en euros la variación puede ser distinta si el tipo de cambio se ha movido."))

# ----------------------------------------------------------------------------- biomasa (AVEBIOM) — autorizado el 14 sep 2026
# De la biomasa, a la comparativa solo va el formato que usa de verdad una casa con estufa: el saco de pellet y
# el hueso de aceituna. El pellet a granel y en palet son el mismo combustible en otro envase, y la astilla pide
# una caldera con silo: si entran, encabezan el ranking y la frase "lo más barato para calentar una casa" deja de
# ser cierta para quien tiene una estufa.
SIN_COMPARATIVA = {"pellet_palet_es", "pellet_granel_es", "astilla_es"}

AVB = {
    "pellet_saco_es": ("PELLET", "SACO de 15 kg", 1 / 15, N("Pellet en saco de 15 kg, con IVA", "Granulés en sac de 15 kg, TTC", "Pellet in sacco da 15 kg, IVA inclusa", "Pellets im 15-kg-Sack, inkl. MwSt.", "Pellets em saco de 15 kg, com IVA"), 4.76),
    "pellet_palet_es": ("PELLET", "PALET de sacos", 1 / 1000, N("Pellet en palet de sacos, con IVA", "Granulés en palette de sacs, TTC", "Pellet in pallet di sacchi, IVA inclusa", "Pellets auf Palette, inkl. MwSt.", "Pellets em palete de sacos, com IVA"), 4.76),
    "pellet_granel_es": ("PELLET", "GRANEL en CISTERNA", 1 / 1000, N("Pellet a granel en cisterna, con IVA", "Granulés en vrac (camion souffleur), TTC", "Pellet sfuso in cisterna, IVA inclusa", "Pellets lose per Tankwagen, inkl. MwSt.", "Pellets a granel em cisterna, com IVA"), 4.76),
    "hueso_granel_es": ("HUESO", "GRANEL en CISTERNA", 1 / 1000, N("Hueso de aceituna a granel en cisterna, con IVA", "Noyaux d’olive en vrac, TTC", "Nocciolino di oliva sfuso, IVA inclusa", "Olivenkerne lose, inkl. MwSt.", "Caroço de azeitona a granel, com IVA"), 4.76),
    "astilla_es": ("ASTILLA", "Astilla a granel", 1 / 1000, N("Astilla de madera a granel (G30), con IVA", "Plaquettes forestières en vrac (G30), TTC", "Cippato sfuso (G30), IVA inclusa", "Hackschnitzel lose (G30), inkl. MwSt.", "Estilha a granel (G30), com IVA"), 4.42),
}
ANUAL = {"es": "media anual", "fr": "moyenne annuelle", "it": "media annua", "de": "Jahresmittel", "pt": "média anual"}
for sid, (pdf, block, factor, name, kwh) in AVB.items():
    fuel = {"PELLET": "pellet", "HUESO": "hueso", "ASTILLA": "astilla"}[pdf]
    register(Serie(
        id=sid, name=name, country="ES", group="hogar", fuel=fuel, unit="EUR/kg", source=SRC_AVEBIOM,
        collector="avebiom", native_freq="Q", expected_every_days=92, stale_after_days=230,
        min_value=0.03, max_value=2.0, max_change_pct=60, kwh_per_unit=kwh, decimals=4, taxes_included=True,
        publishable=True, redistributable=False, en_comparativa=sid not in SIN_COMPARATIVA,
        # El poder calorifico es el de CADA combustible, no el del pellet para los cinco: la astilla entra en
        # la comparativa con 4,42 y la nota decia 4,76. Se decia un numero y se calculaba con otro.
        notes=("Precio medio a consumidor final en España, con 21 % de IVA; trimestral. "
               "Poder calorífico usado para pasarlo a €/kWh: " + ("%.2f" % kwh).replace(".", ",") + " kWh/kg.")))
    register(Serie(
        id=sid + "_anual", name={k: v + " · " + ANUAL[k] for k, v in name.items()},
        country="ES", group="hogar", fuel=fuel, unit="EUR/kg", source=SRC_AVEBIOM,
        collector="avebiom", native_freq="A", expected_every_days=366, stale_after_days=760,
        min_value=0.03, max_value=2.0, max_change_pct=80, kwh_per_unit=kwh, decimals=4, taxes_included=True,
        publishable=True, redistributable=False, en_comparativa=False,
        notes="Media anual publicada por AVEBIOM."))

# ----------------------------------------------------------------------------- leña (índice propio)
register(Serie(
    id="lena_palet_es",
    name=N("Leña dura seca en palet o saca (≥300 kg), entregada en península, con IVA",
           "Bois dur sec en palette (≥300 kg), livré en péninsule, TTC",
           "Legna dura secca in pallet (≥300 kg), consegnata in penisola, IVA inclusa",
           "Trockenes Hartholz auf Palette (≥300 kg), geliefert, inkl. MwSt.",
           "Lenha dura seca em palete (≥300 kg), entregue na península, com IVA"),
    country="ES", group="hogar", fuel="lena", unit="EUR/kg", source=SRC_LENA, collector="lena",
    native_freq="W", expected_every_days=7, stale_after_days=21, min_value=0.10, max_value=1.20,
    # 7 y no 8: adelantado una semana el 22 de octubre de 2026 por decisión de Xavier. Con siete lecturas
    # semanales la línea ya tiene sentido; la regla de los 8 era un margen, no un umbral de calidad.
    max_change_pct=20, kwh_per_unit=4.1, decimals=4, taxes_included=True, min_points=7,
    notes="Mediana entre tiendas online españolas (una referencia representativa por tienda: encina, roble, olivo, haya). Transporte a domicilio incluido; en una de las tiendas el porte se cobra aparte y se suma uno aproximado (media de dos destinos, enero de 2027). Índice de elaboración propia; ver metodología."))
register(Serie(
    id="lena_saco_es",
    name=N("Leña en saco pequeño (8-25 kg), precio en tienda sin portes, con IVA",
           "Bois en petit sac (8-25 kg), prix magasin hors livraison, TTC",
           "Legna in sacco piccolo (8-25 kg), prezzo senza trasporto, IVA inclusa",
           "Brennholz im Kleinsack (8-25 kg), ohne Lieferung, inkl. MwSt.",
           "Lenha em saco pequeno (8-25 kg), preço sem portes, com IVA"),
    country="ES", group="hogar", fuel="lena", unit="EUR/kg", source=SRC_LENA, collector="lena",
    native_freq="W", expected_every_days=7, stale_after_days=21, min_value=0.15, max_value=2.5,
    max_change_pct=25, kwh_per_unit=4.1, decimals=4, taxes_included=True, min_points=8,
    notes="Mediana entre tiendas del precio por kg del saco pequeño. Formato de conveniencia, mucho más caro por kg que el palet."))


# ----------------------------------------------------------------------------- pellet en otros paises
SRC_PROPELLETS = Source(
    name="proPellets Austria, Pelletpreisindex PPI06", url="https://www.propellets.at/aktuelle-pelletpreise",
    license=N("Uso con cita de la fuente (permiso revocable, Impressum de proPellets)", "Usage avec citation de la source (autorisation révocable, mentions légales de proPellets)", "Uso con citazione della fonte (permesso revocabile, note legali di proPellets)", "Nutzung mit Quellenangabe (widerrufliche Erlaubnis, Impressum von proPellets)", "Uso com citação da fonte (permissão revogável, Impressum da proPellets)"),
    license_url="https://www.propellets.at/impressum", attribution="Quelle: proPellets Austria")
SRC_CARMEN = Source(
    name="C.A.R.M.E.N. e.V., Marktpreise Pellets",
    url="https://www.carmen-ev.de/service/marktueberblick/marktpreise-energieholz/marktpreise-pellets/",
    license=N("Uso autorizado por C.A.R.M.E.N. e.V. citando la fuente; sin redistribución",
              "Usage autorisé par C.A.R.M.E.N. e.V. avec citation de la source ; sans redistribution",
              "Uso autorizzato da C.A.R.M.E.N. e.V. citando la fonte; senza ridistribuzione",
              "Nutzung von C.A.R.M.E.N. e.V. mit Quellenangabe genehmigt; keine Weitergabe",
              "Uso autorizado pela C.A.R.M.E.N. e.V. citando a fonte; sem redistribuição"),
    license_url="https://www.carmen-ev.de/service/marktueberblick/marktpreise-energieholz/",
    attribution="Quelle: C.A.R.M.E.N. e.V.")
register(Serie(
    id="pellet_indice_at",
    name=N("Índice de precio del pellet a granel (6 t), enero 2006 = 100",
           "Indice du prix des granulés en vrac (6 t), janvier 2006 = 100",
           "Indice del prezzo del pellet sfuso (6 t), gennaio 2006 = 100",
           "Pelletpreisindex lose Ware (6 t), Jänner 2006 = 100",
           "Índice de preço dos pellets a granel (6 t), janeiro 2006 = 100"),
    country="AT", group="hogar_indice", fuel="pellet", unit="índice ene-2006=100", source=SRC_PROPELLETS,
    collector="pellets_eu", native_freq="M", expected_every_days=31, stale_after_days=75, min_value=20,
    max_value=2000, max_change_pct=40, decimals=2, taxes_included=True, redistributable=False,
    notes="Índice mensual de proPellets Austria (encuesta a más de 50 distribuidores; pellet ENplus A1 a granel, pedido de 6 t)."))
register(Serie(
    id="pellet_granel_de",
    name=N("Pellet a granel (5 t), con IVA", "Granulés en vrac (5 t), TTC", "Pellet sfuso (5 t), IVA inclusa",
           "Pellets lose (5 t), inkl. MwSt.", "Pellets a granel (5 t), com IVA"),
    country="DE", group="hogar", fuel="pellet", unit="EUR/kg", source=SRC_CARMEN, collector="pellets_eu",
    native_freq="M", expected_every_days=31, stale_after_days=75, min_value=0.05, max_value=2.0, max_change_pct=40,
    kwh_per_unit=4.76, decimals=4, taxes_included=True, redistributable=False, solo_vista=True,
    notes="Media alemana del precio de 5 t de pellet a granel, IVA incluido (C.A.R.M.E.N. e.V., encuesta mensual a "
          "unos 50 proveedores). C.A.R.M.E.N. autoriza enseñar la serie citando la fuente, no redistribuirla: por "
          "eso el gráfico va sin los números dentro, la tabla enseña solo el último dato y el anterior, y no hay "
          "descarga. Quien quiera las cifras, en su web."))

# Austria: el precio en euros de proPellets (21 nov 2026). Hasta ahora solo se publicaba su índice (PPI06), porque el
# precio no viene en el Excel. Está en dos gráficos incrustados de su web (23degrees), con los datos en un fichero
# público: granel (6 t) desde 1999 en céntimos por kg y saco de 15 kg desde nov-2021, los dos «inkl. USt.». Mismo
# permiso que el índice: uso citando la fuente, revocable; sin CSV. Como en España y Francia, a la comparativa va el
# saco (lo que compra una casa con estufa) y el granel sale en «frente a Europa». Ver DECISIONES §32.
SRC_PROPELLETS_PRECIO = Source(
    name="proPellets Austria, Preiserhebung (Pelletpreise)", url="https://www.propellets.at/aktuelle-pelletpreise",
    license=SRC_PROPELLETS.license, license_url="https://www.propellets.at/impressum",
    attribution="Quelle: Preiserhebung proPellets Austria")
register(Serie(
    id="pellet_saco_at",
    name=N("Pellet en saco de 15 kg (comprando 1 t, sin portes), con IVA",
           "Granulés en sac de 15 kg (achat d’une tonne, à emporter), TTC",
           "Pellet in sacco da 15 kg (acquisto di 1 t, ritiro in negozio), IVA inclusa",
           "Pellets im 15-kg-Sack (Abnahme 1 t, Selbstabholung), inkl. MwSt.",
           "Pellets em saco de 15 kg (compra de 1 t, levantado na loja), com IVA"),
    country="AT", group="hogar", fuel="pellet", unit="EUR/kg", source=SRC_PROPELLETS_PRECIO, collector="pellets_eu",
    native_freq="M", expected_every_days=31, stale_after_days=75, min_value=0.15, max_value=3.0, max_change_pct=40,
    kwh_per_unit=4.76, decimals=4, taxes_included=True, redistributable=False,
    notes="Precio medio de un saco de 15 kg de pellet ENplus A1 al comprar una tonelada, recogido en tienda, con IVA "
          "(encuesta mensual de proPellets Austria). Se guarda por kg (precio del saco ÷ 15); la web vuelve a "
          "enseñar el precio del saco. Desde noviembre de 2021."))
register(Serie(
    id="pellet_granel_at",
    name=N("Pellet a granel (6 t), con IVA", "Granulés en vrac (6 t), TTC", "Pellet sfuso (6 t), IVA inclusa",
           "Pellets lose (6 t), inkl. MwSt.", "Pellets a granel (6 t), com IVA"),
    country="AT", group="hogar", fuel="pellet", unit="EUR/kg", source=SRC_PROPELLETS_PRECIO, collector="pellets_eu",
    native_freq="M", expected_every_days=31, stale_after_days=75, min_value=0.10, max_value=2.0, max_change_pct=40,
    kwh_per_unit=4.76, decimals=4, taxes_included=True, redistributable=False, en_comparativa=False,
    notes="Precio medio de pellet ENplus A1 a granel en pedidos de 6 t, con IVA (encuesta mensual de proPellets "
          "Austria a más de 50 distribuidores; es el precio del que sale su índice PPI06). Viene en céntimos por kg. "
          "Se publica desde enero de 2006, cuando empieza su recogida sistemática; los meses sueltos de 1999-2005 no."))

# Italia: precio del pellet y de la leña de AIEL (24-nov-2026). AIEL autorizó por escrito usar sus datos con cuatro
# condiciones (cita con enlace a su página de precios, IVA respetado dato a dato, fecha de cada medición y que NO se
# puedan descargar). Se cargan a mano desde las tablas de sus artículos: ver observatorio/collectors/aiel.py.
# Mide en enero, abril y septiembre; cada punto lleva el mes de la medición («M»). Solo lo que AIEL da con IVA.
SRC_AIEL = Source(
    name="AIEL (Associazione Italiana Energie Agroforestali), rilevazione dei prezzi dei biocombustibili",
    url="https://energiadallegno.it/tag/prezzibiocombustibili/",
    license=N("Autorizado por escrito por AIEL el 24-11-2026: citando la fuente con enlace, con IVA y la fecha de cada medición, y sin que los datos se puedan descargar",
              "Autorisé par écrit par l’AIEL le 24-11-2026 : en citant la source avec un lien, TVA et date de chaque relevé indiquées, sans que les données puissent être téléchargées",
              "Autorizzato per iscritto da AIEL il 24-11-2026: citando la fonte con collegamento, con IVA e data di ogni rilevazione, senza che i dati si possano scaricare",
              "Schriftlich genehmigt von AIEL am 24.11.2026: mit Quellenangabe und Link, mit MwSt. und Datum jeder Erhebung, ohne dass die Daten heruntergeladen werden können",
              "Autorizado por escrito pela AIEL em 24-11-2026: citando a fonte com ligação, com IVA e a data de cada medição, sem que os dados possam ser descarregados"),
    license_url="https://energiadallegno.it/tag/prezzibiocombustibili/",
    attribution="Fonte: AIEL, rilevazione dei prezzi dei biocombustibili")
_AIEL_COMUN = dict(country="IT", group="hogar", unit="EUR/kg", source=SRC_AIEL, collector="aiel", native_freq="M",
                   expected_every_days=150, stale_after_days=240, decimals=4, taxes_included=True,
                   publishable=True, redistributable=False, sin_descarga=True,
                   frecuencia_texto=N("tres mediciones al año (enero, abril y septiembre)", "trois relevés par an (janvier, avril et septembre)",
                                      "tre rilevazioni l’anno (gennaio, aprile e settembre)", "drei Erhebungen im Jahr (Januar, April und September)",
                                      "três medições por ano (janeiro, abril e setembro)"))
register(Serie(
    id="pellet_saco_it",
    name=N("Pellet en saco de 15 kg (ENplus A1), con IVA", "Granulés en sac de 15 kg (ENplus A1), TTC",
           "Pellet in sacco da 15 kg (ENplus A1), IVA inclusa", "Pellets im 15-kg-Sack (ENplus A1), inkl. MwSt.",
           "Pellets em saco de 15 kg (ENplus A1), com IVA"),
    fuel="pellet", min_value=0.15, max_value=2.0, max_change_pct=40, kwh_per_unit=4.76, **_AIEL_COMUN,
    nota=N("Media nacional de AIEL del saco de 15 kg, con IVA y sin transporte. Cada dato lleva el mes de la medición. Desde abril de 2024: antes AIEL daba este precio sin IVA.",
           "Moyenne nationale de l’AIEL pour le sac de 15 kg, TVA comprise, hors transport. Chaque donnée porte le mois du relevé. Depuis avril 2024 : avant, l’AIEL publiait ce prix hors TVA.",
           "Media nazionale AIEL del sacco da 15 kg, IVA inclusa, trasporto escluso. Ogni dato porta il mese della rilevazione. Dall’aprile 2024: prima AIEL pubblicava questo prezzo IVA esclusa.",
           "Landesdurchschnitt von AIEL für den 15-kg-Sack, inkl. MwSt., ohne Transport. Jeder Wert trägt den Monat der Erhebung. Seit April 2024: davor veröffentlichte AIEL diesen Preis ohne MwSt.",
           "Média nacional da AIEL do saco de 15 kg, com IVA e sem transporte. Cada dado tem o mês da medição. Desde abril de 2024: antes, a AIEL dava este preço sem IVA."),
    notes="Media nacional (Totale complessivo) de AIEL del saco de 15 kg de pellet ENplus A1, al consumidor, con IVA, "
          "sin transporte; mediciones de enero, abril y septiembre. Se guarda por kg (precio del saco ÷ 15); la web "
          "vuelve a enseñar el saco. Desde abril de 2024: antes las tablas de AIEL van sin IVA."))
register(Serie(
    id="pellet_granel_it",
    name=N("Pellet a granel en camión cisterna (ENplus A1), con IVA", "Granulés en vrac livrés en camion souffleur (ENplus A1), TTC",
           "Pellet sfuso in autobotte (ENplus A1), IVA inclusa", "Pellets lose per Tankwagen (ENplus A1), inkl. MwSt.",
           "Pellets a granel em camião-cisterna (ENplus A1), com IVA"),
    fuel="pellet", min_value=0.10, max_value=1.5, max_change_pct=40, kwh_per_unit=4.76, en_comparativa=False, **_AIEL_COMUN,
    nota=N("Media nacional de AIEL para una entrega de 6 t a 50 km, con IVA. En enero de 2025 AIEL cambió el método de este dato: los anteriores no son comparables y no se publican.",
           "Moyenne nationale de l’AIEL pour une livraison de 6 t à 50 km, TVA comprise. En janvier 2025, l’AIEL a changé de méthode pour cette donnée : les précédentes ne sont pas comparables et ne sont pas publiées.",
           "Media nazionale AIEL per una consegna di 6 t a 50 km, IVA inclusa. A gennaio 2025 AIEL ha cambiato il metodo di rilevazione di questo prezzo: i dati precedenti non sono confrontabili e non si pubblicano.",
           "Landesdurchschnitt von AIEL für eine Lieferung von 6 t über 50 km, inkl. MwSt. Im Januar 2025 hat AIEL die Methode geändert: frühere Werte sind nicht vergleichbar und werden nicht veröffentlicht.",
           "Média nacional da AIEL para uma entrega de 6 t a 50 km, com IVA. Em janeiro de 2025 a AIEL mudou o método deste dado: os anteriores não são comparáveis e não se publicam."),
    notes="Media nacional de AIEL del pellet ENplus A1 entregado en camión cisterna (6 t a 50 km), con IVA, en €/t "
          "(se guarda por kg). Desde enero de 2025, cuando AIEL cambió el método de este dato: lo de antes no se "
          "publica y ninguna variación cruza el cambio."))
register(Serie(
    id="lena_a1_it",
    name=N("Leña de clase A1 (humedad 20 %), con IVA", "Bois de chauffage classe A1 (humidité 20 %), TTC",
           "Legna da ardere classe A1 (umidità 20%), IVA inclusa", "Brennholz Klasse A1 (20 % Feuchte), inkl. MwSt.",
           "Lenha de classe A1 (humidade 20 %), com IVA"),
    fuel="lena", min_value=0.08, max_value=0.8, max_change_pct=40, kwh_per_unit=4.1, **_AIEL_COMUN,
    nota=N("Media nacional de AIEL de la leña de clase A1 (humedad 20 %), recogida en origen, con IVA. Desde enero de 2025.",
           "Moyenne nationale de l’AIEL pour le bois classe A1 (humidité 20 %), pris au départ, TVA comprise. Depuis janvier 2025.",
           "Media nazionale AIEL della legna in classe A1 (umidità 20%), franco partenza, IVA inclusa. Dal gennaio 2025.",
           "Landesdurchschnitt von AIEL für Brennholz der Klasse A1 (20 % Feuchte), ab Lager, inkl. MwSt. Seit Januar 2025.",
           "Média nacional da AIEL da lenha de classe A1 (humidade 20 %), à saída do produtor, com IVA. Desde janeiro de 2025."),
    notes="Media nacional de AIEL de la leña de clase A1 (humedad M20), al consumidor, recogida en origen (franco "
          "partenza), con IVA, en €/t (se guarda por kg). Desde enero de 2025."))

# Francia: precio oficial del pellet a los hogares (21 nov 2026). Lo publica el SDES (servicio de estadística del
# ministerio de la Transición Ecológica) en su «Conjoncture mensuelle de l'énergie», con datos del CEEB (Centre
# d'études de l'économie du bois), en euros por tonelada con impuestos, desde enero de 2007. Licencia Ouverte
# (Etalab 2.0): se puede publicar y redistribuir citando la fuente, así que estas dos sí llevan CSV.
# El dato es TRIMESTRAL aunque el fichero sea mensual (repite el valor en los tres meses del trimestre): se guarda un
# punto por trimestre, fechado el primer día, como el de AVEBIOM. Ver DECISIONES §29.
SRC_SDES_BOIS = Source(
    name="SDES, Conjoncture mensuelle de l'énergie (prix ménages bois, données CEEB)",
    url="https://www.statistiques.developpement-durable.gouv.fr/catalogue?page=datafile"
        "&datafileRid=0bf930dc-bfac-4e6f-a063-ec1774c6d029",
    license="Licence Ouverte / Etalab 2.0", license_url="https://www.etalab.gouv.fr/licence-ouverte-open-licence/",
    attribution="Source : SDES, Conjoncture mensuelle de l'énergie (prix ménages bois, données CEEB), Licence Ouverte")
# Como en España: a la comparativa va el saco, que es lo que compra una casa con estufa; el granel pide silo.
SDES_BOIS = {
    "pellet_saco_fr": ("PX_BOIS_GRANSACS_TONNE", True,
                       N("Pellet en sacos, con IVA", "Granulés en sacs, TTC", "Pellet in sacchi, IVA inclusa",
                         "Pellets in Säcken, inkl. MwSt.", "Pellets em sacos, com IVA"),
                       "Precio de la tonelada de pellet en sacos. La web lo enseña también por saco de 15 kg (el "
                       "formato habitual) multiplicando, sin más: el SDES no publica el precio de un saco suelto."),
    "pellet_granel_fr": ("PX_BOIS_GRANVRAC_TONNE", False,
                         N("Pellet a granel, con IVA", "Granulés en vrac, TTC", "Pellet sfuso, IVA inclusa",
                           "Pellets lose, inkl. MwSt.", "Pellets a granel, com IVA"),
                         "Precio de la tonelada de pellet a granel («en vrac»: se entrega suelto, para caldera con silo)."),
}
for sid, (_col, comparativa, name, nota) in SDES_BOIS.items():
    register(Serie(
        id=sid, name=name, country="FR", group="hogar", fuel="pellet", unit="EUR/kg", source=SRC_SDES_BOIS,
        collector="sdes_bois", native_freq="Q",
        # El trimestre sale unos cuatro meses después de cerrarse (el 2.º de 2026, en la entrega del 6 de noviembre)
        # y el punto va fechado el primer día del trimestre: justo antes de llegar el siguiente, el último tiene
        # ya unos 310 días. 380 deja dos meses de margen para una entrega que se retrase.
        expected_every_days=92, stale_after_days=380,
        min_value=0.03, max_value=2.0, max_change_pct=60, kwh_per_unit=4.76, taxes_included=True,
        # La fuente da €/t con hasta cuatro decimales: siete decimales en €/kg lo guardan tal cual, sin redondear.
        decimals=7, publishable=True, redistributable=True, en_comparativa=comparativa,
        notes=("Precio medio a consumidor final en Francia, con impuestos (TTC); trimestral. " + nota + " "
               "Poder calorífico usado para pasarlo a €/kWh: 4,76 kWh/kg, el mismo que en España y Alemania "
               "(el SDES usa 4,6 kWh/kg en su propio precio por 100 kWh).")))

# Francia: precio de la leña en troncos para los hogares (21 nov 2026). Lo publica la ADEME (agencia pública francesa
# de la transición ecológica) a partir de su encuesta anual a revendedores profesionales, en data.ademe.fr, con
# Licence Ouverte: se puede publicar y redistribuir citando la fuente. Viene en euros por MWh PCI, no por estéreo: se
# guarda tal cual, y el paso a €/kWh es dividir entre mil, sin poder calorífico que poner nosotros. Ver DECISIONES §30.
SRC_ADEME_BOIS = Source(
    name="ADEME, Prix des combustibles bois pour le chauffage domestique (enquête annuelle)",
    url="https://data.ademe.fr/datasets/prix-bois-domestique",
    license="Licence Ouverte / Etalab", license_url="https://www.etalab.gouv.fr/licence-ouverte-open-licence/",
    attribution="Source : ADEME, Prix des combustibles bois pour le chauffage domestique, Licence Ouverte")
# serie -> (combustible tal como lo escribe la ADEME en «type_combustible», columna de precio)
ADEME_BOIS = {"lena_buche_fr": ("Bûches de 33 cm", "prix_non_livre")}
register(Serie(
    id="lena_buche_fr",
    name=N("Leña en troncos de 33 cm, sin entrega a domicilio", "Bûches de 33 cm, prix non livré",
           "Legna in ciocchi da 33 cm, senza consegna", "Scheitholz 33 cm, ohne Lieferung",
           "Lenha em toros de 33 cm, sem entrega ao domicílio"),
    country="FR", group="hogar", fuel="lena", unit="EUR/MWh", source=SRC_ADEME_BOIS, collector="ademe_bois",
    # Encuesta de septiembre-octubre que se publica al año siguiente (la de 2025, el 22 de octubre de 2026). El punto
    # va fechado el 1 de enero del año de la encuesta, así que cuando llega ya tiene unos 660 días, y justo antes
    # del siguiente, unos 1.030. 1.100 deja dos meses de margen para una entrega que se retrase.
    native_freq="A", expected_every_days=366, stale_after_days=1100, min_value=5, max_value=300,
    max_change_pct=40, kwh_per_unit=1000.0, decimals=2,
    # La ADEME no dice en el fichero si el precio lleva impuestos (casi seguro que sí: ver FUENTES §4.11). Mientras no
    # se compruebe en su informe, no se afirma ni una cosa ni otra.
    taxes_included=None, redistributable=True,
    notes=("Precio medio nacional de la leña en troncos de 33 cm vendida por profesionales, recogida por el "
           "comprador (sin entrega a domicilio), en euros por MWh PCI, que es como lo publica la ADEME. Para "
           "pasarlo a estéreo la ADEME usa 2.000 kWh por estéreo: el precio de un estéreo es el doble del de un "
           "MWh. Encuesta anual a revendedores (en septiembre y octubre; la de 2024 se hizo en el primer "
           "trimestre). No incluye la leña «a hacer», la de los montes comunales ni el mercado informal.")))


# ----------------------------------------------------------------------------- materias primas del vitroceramico
# Lo que hay dentro del cristal de una chimenea. El vitroceramico es un vidrio de ALUMINOSILICATO DE LITIO: por eso
# el litio no es un extra, es lo que le da la dilatacion casi nula y, con ella, el aguante al choque termico.
# Todos salen del comercio exterior de la UE (Comext): valor declarado dividido por kilos. Es un VALOR UNITARIO DE
# IMPORTACION, no una cotizacion, y en los materiales baratos y de mucho volumen el flete pesa mas que el material.
SRC_COMEXT = Source(
    name="Eurostat, Comercio exterior de la UE (Comext)",
    url="https://ec.europa.eu/eurostat/web/international-trade-in-goods/database",
    license=N("CC BY 4.0", "CC BY 4.0", "CC BY 4.0", "CC BY 4.0", "CC BY 4.0"),
    license_url="https://ec.europa.eu/eurostat/web/main/help/copyright-notice",
    attribution="Fuente: Eurostat, Comext")

AVISO_UNITARIO = ("Precio medio de importación en la UE: el valor declarado en aduana dividido por los kilos. "
                  "No es una cotización de mercado: mezcla grados, orígenes y contratos, así que lo que tiene "
                  "sentido mirar es la tendencia y no el escalón de un mes.")

COMEXT = {
    "litio_eu": ("28369100", 1.0, 200.0, 4,
                 N("Carbonato de litio, precio de importación en la UE",
                   "Carbonate de lithium, prix à l’import dans l’UE",
                   "Carbonato di litio, prezzo all’import nell’UE",
                   "Lithiumcarbonat, Importpreis in der EU",
                   "Carbonato de lítio, preço de importação na UE"),
                 "Es el ingrediente que define el vitrocerámico: un vidrio de aluminosilicato de litio dilata casi "
                 "nada al calentarse, y por eso el cristal de una chimenea aguanta el choque térmico."),
    "sosa_eu": ("28362000", 0.05, 3.0, 4,
                N("Carbonato de sodio (sosa), precio de importación en la UE",
                  "Carbonate de sodium (soude), prix à l’import dans l’UE",
                  "Carbonato di sodio (soda), prezzo all’import nell’UE",
                  "Natriumcarbonat (Soda), Importpreis in der EU",
                  "Carbonato de sódio (soda), preço de importação na UE"),
                "Es el fundente clásico del vidrio: baja la temperatura a la que funde la arena y, con ella, el gas "
                "que se gasta en el horno."),
    "silice_eu": ("25051000", 0.01, 2.0, 4,
                  N("Arena de sílice, precio de importación en la UE",
                    "Sable siliceux, prix à l’import dans l’UE",
                    "Sabbia silicea, prezzo all’import nell’UE",
                    "Quarzsand, Importpreis in der EU",
                    "Areia de sílica, preço de importação na UE"),
                  "Es el grueso de cualquier vidrio. Ojo con esta serie en particular: la arena vale poco y pesa "
                  "mucho, así que el precio medio lo mueve sobre todo el transporte y de dónde venga cada "
                  "cargamento. Sirve la tendencia de años, no el mes."),
    "alumina_eu": ("28182000", 0.05, 5.0, 4,
                   N("Óxido de aluminio (alúmina), precio de importación en la UE",
                     "Oxyde d’aluminium (alumine), prix à l’import dans l’UE",
                     "Ossido di alluminio (allumina), prezzo all’import nell’UE",
                     "Aluminiumoxid (Tonerde), Importpreis in der EU",
                     "Óxido de alumínio (alumina), preço de importação na UE"),
                   "La otra mitad del aluminosilicato: es lo que da al vitrocerámico su resistencia mecánica y "
                   "química."),
    "titanio_eu": ("28230000", 0.3, 20.0, 4,
                   N("Óxido de titanio, precio de importación en la UE",
                     "Oxyde de titane, prix à l’import dans l’UE",
                     "Ossido di titanio, prezzo all’import nell’UE",
                     "Titanoxid, Importpreis in der EU",
                     "Óxido de titânio, preço de importação na UE"),
                   "Nucleante: es lo que hace que el vidrio cristalice de forma controlada en el tratamiento "
                   "térmico (ceramización) y se convierta en vitrocerámica. También es el pigmento blanco de las pinturas."),
    "circonio_eu": ("28256000", 0.5, 60.0, 4,
                    N("Óxido de circonio, precio de importación en la UE",
                      "Oxyde de zirconium, prix à l’import dans l’UE",
                      "Ossido di zirconio, prezzo all’import nell’UE",
                      "Zirconiumoxid, Importpreis in der EU",
                      "Óxido de zircónio, preço de importação na UE"),
                    "El otro nucleante, y lo que aguanta el desgaste del horno: los refractarios que tocan el "
                    "vidrio fundido llevan circonio."),
}
for sid, (codigo, lo, hi, dec, name, para_que) in COMEXT.items():
    register(Serie(
        id=sid, name=name, country="EU", group="industria", fuel="indice", unit="EUR/kg", source=SRC_COMEXT,
        collector="comext", native_freq="M", expected_every_days=31, stale_after_days=110,
        min_value=lo, max_value=hi, max_change_pct=80, decimals=dec, subgrupo="vidrio",
        notes=para_que + " " + AVISO_UNITARIO))

# ----------------------------------------------------------------------------- la energia que paga una fabrica
ENERGIA_IND = {
    "electricidad": ("nrg_pc_205", "EUR/kWh", 0.02, 1.0,
                     N("Electricidad para la industria (500-2.000 MWh/año), sin impuestos recuperables",
                       "Électricité pour l’industrie (500-2 000 MWh/an), hors taxes récupérables",
                       "Elettricità per l’industria (500-2.000 MWh/anno), senza imposte recuperabili",
                       "Industriestrom (500-2.000 MWh/Jahr), ohne erstattungsfähige Steuern",
                       "Eletricidade para a indústria (500-2.000 MWh/ano), sem impostos recuperáveis"),
                     "Lo que paga de verdad una industria mediana, no un hogar: banda de consumo industrial y sin el "
                     "IVA ni los impuestos que la empresa recupera. Eurostat nrg_pc_205."),
    "gas": ("nrg_pc_203", "EUR/kWh", 0.005, 0.5,
            N("Gas natural para la industria (1.000-10.000 GJ/año), sin impuestos recuperables",
              "Gaz naturel pour l’industrie (1 000-10 000 GJ/an), hors taxes récupérables",
              "Gas naturale per l’industria (1.000-10.000 GJ/anno), senza imposte recuperabili",
              "Erdgas für die Industrie (1.000-10.000 GJ/Jahr), ohne erstattungsfähige Steuern",
              "Gás natural para a indústria (1.000-10.000 GJ/ano), sem impostos recuperáveis"),
            "El horno de vidrio funde a unos 1.600 °C con gas, así que la energía "
            "pesa mucho en su coste. Eurostat nrg_pc_203."),
}
for clave, (ds, unidad, lo, hi, nombre, nota) in ENERGIA_IND.items():
    for cc in ("ES", "FR", "IT", "DE", "PT"):
        register(Serie(
            id=f"{clave}_industria_{cc.lower()}", name=nombre, country=cc, group="industria",
            fuel="electricidad" if clave == "electricidad" else "gas", unit=unidad, source=SRC_EUROSTAT,
            collector="eurostat_nrg_ind", native_freq="S", expected_every_days=183, stale_after_days=520,
            min_value=lo, max_value=hi, max_change_pct=60, decimals=4, taxes_included=False, subgrupo="energia",
            notes=nota))

# ----------------------------------------------------------------------------- lo que compra un fabricante de estufas
STS_ES = {
    "ipri_electronica_es": (N("Precios industriales: productos electrónicos (NACE C26)",
                              "Prix à la production : produits électroniques (NACE C26)",
                              "Prezzi alla produzione: prodotti elettronici (NACE C26)",
                              "Erzeugerpreise: elektronische Erzeugnisse (NACE C26)",
                              "Preços industriais: produtos eletrónicos (NACE C26)"),
                            "Placas de control, sondas de temperatura y programadores de las estufas de pellet."),
    "ipri_motores_es": (N("Precios industriales: motores y turbinas (NACE C28.11)",
                          "Prix à la production : moteurs et turbines (NACE C28.11)",
                          "Prezzi alla produzione: motori e turbine (NACE C28.11)",
                          "Erzeugerpreise: Motoren und Turbinen (NACE C28.11)",
                          "Preços industriais: motores e turbinas (NACE C28.11)"),
                        "Referencia aproximada: no hay un índice propio de ventiladores; esta rama (motores y turbinas) es la más cercana."),
    "ipri_tornilleria_es": (N("Precios industriales: pernos y tornillería (NACE C25.94)",
                              "Prix à la production : boulonnerie et visserie (NACE C25.94)",
                              "Prezzi alla produzione: bulloni e viteria (NACE C25.94)",
                              "Erzeugerpreise: Schrauben und Verbindungselemente (NACE C25.94)",
                              "Preços industriais: parafusos e ferragens (NACE C25.94)"),
                            "Herrajes, bisagras y tornillería del cuerpo y de la puerta."),
    "ipri_carton_es": (N("Precios industriales: envases de cartón (NACE C17.21)",
                         "Prix à la production : emballages en carton (NACE C17.21)",
                         "Prezzi alla produzione: imballaggi di cartone (NACE C17.21)",
                         "Erzeugerpreise: Verpackungen aus Karton (NACE C17.21)",
                         "Preços industriais: embalagens de cartão (NACE C17.21)"),
                       "El embalaje de un aparato pesado y frágil no es un coste menor, y casi nadie lo mira."),
    "ipri_pigmentos_es": (N("Precios industriales: colorantes y pigmentos (NACE C20.12)",
                            "Prix à la production : colorants et pigments (NACE C20.12)",
                            "Prezzi alla produzione: coloranti e pigmenti (NACE C20.12)",
                            "Erzeugerpreise: Farbmittel und Pigmente (NACE C20.12)",
                            "Preços industriais: corantes e pigmentos (NACE C20.12)"),
                          "Lo más cercano que hay con licencia abierta al coste de la pintura de alta temperatura: "
                          "Eurostat no publica el índice de pinturas y barnices en ningún país."),
}
# Las mismas ramas, pais por pais. Comprobado en Eurostat el 15 sep 2026: España, Francia, Italia y Alemania
# publican las diez; Portugal solo el vidrio y la electronica. Lo que no publica un pais, sencillamente no sale.
# Revisado el 21 nov 2026: Portugal tambien da los aparatos domesticos (C27.5, como Francia), que van arriba en
# STS. De las demas solo publica la clase de tres cifras (C25.2, C23.9, C25.9, C17.2, C20.1), que es otro indice;
# la siderurgia (C24.1) es confidencial y la electronica (C26) sigue plana en 100,6. FUENTES.md lo detalla.
RAMAS_PAIS = {
    "electronica":            ("chimenea", ("ES", "FR", "IT", "DE")),
    "motores":                ("chimenea", ("ES", "FR", "IT", "DE")),
    "tornilleria":            ("chimenea", ("ES", "FR", "IT", "DE")),
    "carton":                 ("chimenea", ("ES", "FR", "IT", "DE")),
    "pigmentos":              ("chimenea", ("ES", "FR", "IT", "DE")),
    "radiadores_calderas":    ("chimenea", ("FR", "IT", "DE")),
    "aislantes_refractarios": ("chimenea", ("FR", "IT", "DE")),
    "vidrio":                 ("vidrio",   ("PT",)),
}
RAMAS_NOMBRE = {
    "radiadores_calderas": (N("Precios industriales: radiadores y calderas (NACE C25.21)",
                              "Prix à la production : radiateurs et chaudières (NACE C25.21)",
                              "Prezzi alla produzione: radiatori e caldaie (NACE C25.21)",
                              "Erzeugerpreise: Heizkörper und Heizkessel (NACE C25.21)",
                              "Preços industriais: radiadores e caldeiras (NACE C25.21)"),
                            "Lo que cobran las fábricas de radiadores y calderas de calefacción."),
    "aislantes_refractarios": (N("Precios industriales: otros minerales no metálicos, aislantes (NACE C23.99)",
                                 "Prix à la production : autres minéraux non métalliques, isolants (NACE C23.99)",
                                 "Prezzi alla produzione: altri minerali non metallici, isolanti (NACE C23.99)",
                                 "Erzeugerpreise: sonstige Mineralerzeugnisse, Dämmstoffe (NACE C23.99)",
                                 "Preços industriais: outros minerais não metálicos, isolantes (NACE C23.99)"),
                               "La vermiculita y las placas refractarias del interior del hogar."),
}
for sid, (name, para_que) in STS_ES.items():
    register(Serie(
        id=sid, name=name, country="ES", group="industria", fuel="indice", unit="índice 2021=100",
        source=SRC_EUROSTAT, collector="eurostat_sts", native_freq="M", expected_every_days=31,
        stale_after_days=100, min_value=5, max_value=1000, max_change_pct=25, decimals=1, subgrupo="chimenea",
        notes=para_que + " Índice de precios de producción, mercado interior, 2021=100 (Eurostat sts_inppd_m)."))

for rama, (familia, paises) in RAMAS_PAIS.items():
    if rama in RAMAS_NOMBRE:
        nombre, para_que = RAMAS_NOMBRE[rama]
    else:
        nombre, para_que = STS_ES[f"ipri_{rama}_es"] if f"ipri_{rama}_es" in STS_ES else (
            N("Precios industriales: vidrio y productos de vidrio (NACE C23.1)",
              "Prix à la production : verre et articles en verre (NACE C23.1)",
              "Prezzi alla produzione: vetro e prodotti in vetro (NACE C23.1)",
              "Erzeugerpreise: Glas und Glaswaren (NACE C23.1)",
              "Preços industriais: vidro e produtos de vidro (NACE C23.1)"),
            "Lo que cobran las fábricas de vidrio.")
    for cc in paises:
        sid = f"ipri_{rama}_{cc.lower()}"
        if sid in STS_ES:
            continue                    # ya registrada arriba con el bucle de España
        register(Serie(
            id=sid, name=nombre, country=cc, group="industria", fuel="indice", unit="índice 2021=100",
            source=SRC_EUROSTAT, collector="eurostat_sts", native_freq="M", expected_every_days=31,
            stale_after_days=100, min_value=5, max_value=1000, max_change_pct=25, decimals=1, subgrupo=familia,
            notes=para_que + " Índice de precios de producción, mercado interior, 2021=100 (Eurostat sts_inppd_m)."))

# ----------------------------------------------------------------------------- contraste: fioul de Francia
SRC_FR_ECOLOGIE = Source(
    name="Ministere de la Transition ecologique (Francia), Prix des produits petroliers",
    url="https://www.ecologie.gouv.fr/prix-des-produits-petroliers", license="Licence Ouverte / etalab-2.0",
    license_url="https://www.etalab.gouv.fr/licence-ouverte-open-licence/",
    attribution="Source : Ministere de la Transition ecologique")
register(Serie(
    id="fioul_fr_ministere",
    name=N("Fioul domestique (2.000-4.999 l), con impuestos — fuente nacional",
           "Fioul domestique (2 000-4 999 l), TTC — source nationale",
           "Gasolio da riscaldamento (2.000-4.999 l), tasse incluse — fonte nazionale",
           "Heizöl (2.000-4.999 l), inkl. Steuern — nationale Quelle",
           "Gasóleo de aquecimento (2.000-4.999 l), com impostos — fonte nacional"),
    country="FR", group="hogar", fuel="gasoleo", unit="EUR/l", source=SRC_FR_ECOLOGIE, collector="fr_fioul",
    native_freq="W", expected_every_days=7, stale_after_days=28, min_value=0.2, max_value=4.0, max_change_pct=30,
    kwh_per_unit=10.0, decimals=4, taxes_included=True, hidden=True,
    notes="Solo para contrastar el Weekly Oil Bulletin (es el mismo dato que Francia comunica a la Comision)."))
