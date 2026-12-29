"""Clase base de los recolectores.

Un recolector descarga UNA fuente y devuelve puntos para una o varias series:
    {serie_id: [(fecha, valor), ...], ...}
Debe lanzar excepción si la fuente no responde o el formato no es el esperado (eso es un FALLO DE EJECUCIÓN,
distinto de un dato sospechoso, que va a cuarentena). `min_records` protege contra descargas vacías o truncadas.
"""
from __future__ import annotations


class Collector:
    # Cada cuantos dias deberia ejecutarse. Sirve para detectar un recolector que ha dejado de correr,
    # que es un fallo que no da error: las series se quedan congeladas y la web sigue enseñando su ultima
    # fecha. Paso con comext y eurostat_nrg_ind, cinco semanas (DECISIONES 27).
    cada_dias = 1
    name: str = "base"
    series: list[str] = []          # ids de las series que produce
    min_records: int = 1            # nº mínimo de puntos totales que debe devolver una descarga
    supports_backfill: bool = True  # si la fuente da histórico completo en cada descarga
    # optional=True: la fuente no alimenta nada que esté publicado (p. ej. está pendiente de autorización), así que
    # si falla se anota en el resumen semanal pero NO se manda un aviso de incidencia ni se marca la ejecución en
    # rojo. Evita alarmas por algo que no rompe nada en la web.
    optional: bool = False
    # Al cuantos fallos seguidos se avisa. Subirlo solo en una fuente que no se publica y cuyo dato cambia despacio.
    avisar_tras: int = 2

    def fetch(self, *, backfill: bool = False) -> dict[str, list[tuple]]:
        raise NotImplementedError

    def check(self, result: dict[str, list[tuple]]) -> None:
        total = sum(len(v) for v in result.values())
        if total < self.min_records:
            raise RuntimeError(f"{self.name}: solo {total} registros (mínimo esperado {self.min_records}); "
                               f"la fuente ha cambiado de formato o la descarga está incompleta")
