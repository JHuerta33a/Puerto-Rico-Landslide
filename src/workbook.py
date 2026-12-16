from extra import *
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from datetime import datetime
import textwrap

wb = Workbook()
wb.remove(wb.active)


def sheet(name, head, rows, widths=None, freeze="B2", note=False):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = freeze
    widths = widths or [max(14, min(25, len(x) + 1)) for x in head]
    for j, v in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = v
    ws.append(head)
    ws.row_dimensions[1].height = 46
    for j, cell in enumerate(ws[1]):
        cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="155C64")
        cell.alignment = Alignment(
            wrap_text=True, vertical="center", horizontal="center"
        )
    for r, row in enumerate(rows, 2):
        assert len(row) == len(head), (name, len(row), len(head))
        for j, v in enumerate(row, 1):
            if pd.isna(v):
                v = None
            if isinstance(v, (bool, np.bool_)):
                v = flag(v)
            cell = ws.cell(r, j, v)
            if r % 2 == 0:
                cell.fill = fills[0]
            if isinstance(v, (float, np.floating)):
                cell.number_format = "0.00"
            if isinstance(v, (pd.Timestamp, datetime)):
                cell.number_format = (
                    "yyyy-mm-dd hh:mm" if v.hour or v.minute else "yyyy-mm-dd"
                )
            if note:
                cell.alignment = align
            if isinstance(v, str) and v == "Sí":
                cell.fill = fills[1]
        if note:
            ws.row_dimensions[r].height = max(
                32,
                17
                * max(
                    len(textwrap.wrap(str(v), width=int(w * 0.86)))
                    for v, w in zip(row, widths)
                ),
            )
    if not note:
        ws.auto_filter.ref = ws.dimensions
    return ws


fills = [PatternFill("solid", fgColor=v) for v in ["F0F6F5", "CDEAE0"]]
align = Alignment(wrap_text=True, vertical="center")
sheet(
    "Guía",
    ["Hoja o concepto", "Cómo leer los datos"],
    [
        [
            "Alcance",
            "18 estaciones de Puerto Rico. Inventario del 08/08/2020 al 27/11/2023, con 200 reportes en 84 fechas. Los datos posteriores describen las condiciones observadas fuera del inventario.",
        ],
        [
            "Distribución",
            "Una fila por estación y fuente de precipitación. La disponibilidad de las dos fuentes difiere. Azul equivale a día del inventario sin reporte asignado. Rojo equivale a fecha con reporte y mediciones válidas. Dorado indica fecha posterior.",
        ],
        [
            "Periodos comunes",
            "Solo fechas con las dos fuentes y saturación. Incluye días con y sin reporte durante el inventario. P90 es el percentil 90 de lluvia en cada periodo.",
        ],
        [
            "Puntos rojos",
            "Cada estación y fecha aparece una vez por fuente disponible. Varios ID pueden compartir punto. Un reporte puede estar asociado a más de una estación dentro de 10 km. Los rangos se calculan contra los puntos azules de la misma estación y fuente.",
        ],
        [
            "Rangos locales",
            "Rango de 0 a 100 = 100 × (número inferior + mitad de los empates) / total. Alto indica rango ≥75. El porcentaje de saturación S es una medición normalizada distinta de su rango.",
        ],
        [
            "Comparación mensual",
            "Para cada punto rojo, la referencia son los puntos azules de la misma estación, fuente, mes y año. Las diferencias restan la mediana mensual a la observación. La fracción conjunta usa los rangos de todo el inventario.",
        ],
        [
            "Pares de lluvia",
            "Solo los 77 días con reporte y ambas fuentes. La diferencia con signo corresponde a MRMS menos pluviómetro.",
        ],
        [
            "Series por estación",
            "Una fila por fuente y duración. Cada estación y fecha con serie completa se cuenta una vez. La lluvia previa excluye el día 0. El cambio de S se expresa en puntos porcentuales (pp) y compara el inicio con las 00:00 del día 0.",
        ],
        [
            "200 reportes",
            "Una fila por ID. Se conserva la estación elegida en las gráficas de líneas. Una casilla en blanco indica ausencia de medición válida. P = pluviómetro, M = MRMS, S = saturación. Los acumulados requieren todos los días correspondientes. Los cambios solo requieren los extremos.",
        ],
        [
            "Ventanas completas",
            "La marca de serie completa exige todas las fechas, incluido el día 0. Una fuente debe estar disponible durante toda la ventana. La selección por estación y fecha elimina repeticiones de la misma serie.",
        ],
        [
            "Ventanas únicas",
            "Se incluyen los 115 pares de estación y fecha seleccionados en las series con estación, incluso si faltan mediciones. ID agrupados comparten la misma serie. Los 53 reportes sin estación permanecen en 200 reportes y usan MRMS en el lugar del deslave.",
        ],
        [
            "Todos los puntos",
            "Cada fila representa una estación y fecha con al menos un par válido de precipitación y saturación en las gráficas de dispersión. La lluvia de cada fuente se muestra solo si pudo representarse.",
        ],
        [
            "Tiempo y suelo",
            "Hora de Puerto Rico. En dispersión, lluvia en 24 h hasta las 23:00 y media de S en las 24 h que terminan a las 23:00 del día anterior. En líneas, lluvia del día calendario y S a las 00:00. S = 100 × contenido volumétrico / máximo válido del canal profundo.",
        ],
        [
            "Fuentes locales",
            "Dias_con_deslave_por_estacion.xlsx, Dias_omitidos_y_motivos.xlsx, archivos stations_clean, station_mrms.parquet, radar_horario_orocovis.parquet y Series_lineales_y_dia_0.xlsx.",
        ],
    ],
    widths=[29, 102],
    note=True,
)
sheet(
    "Distribución",
    [
        "Estación",
        "Fuente",
        "Inicio del archivo",
        "Fin del archivo",
        "Primer punto",
        "Último punto",
        "Azules",
        "Rojos",
        "Dorados",
        "Mediana azul mm",
        "Mediana azul S %",
        "Mediana roja mm",
        "Mediana roja S %",
        "Rango mediano rojo lluvia",
        "Rango mediano rojo S",
        "Rojos altos en ambas",
        "Mediana posterior mm",
        "Mediana posterior S %",
        "P90 azul mm",
        "P90 posterior mm",
        "Canal profundo",
    ],
    [summary_station(st, k) for st in stns for k in src],
    widths=[19, 18, 23, 23, 17, 17] + [17] * 14 + [32],
    freeze="C2",
)
sheet(
    "Periodos comunes",
    [
        "Estación",
        "Periodo",
        "Días comunes",
        "Mediana S %",
        "P90 pluviómetro mm",
        "P90 MRMS mm",
        "Mediana pluviómetro mm",
        "Mediana MRMS mm",
    ],
    [
        [
            st,
            pe,
            len(g),
            g.sat.median(),
            g.p.quantile(0.9),
            g.m.quantile(0.9),
            g.p.median(),
            g.m.median(),
        ]
        for st in stns
        for pe in ["durante", "después"]
        for g in [u[(u.st == st) & (u.period == pe)]]
    ],
    freeze="C2",
)
sheet(
    "Puntos rojos",
    [
        "Estación",
        "Fecha",
        "Fuente",
        "ID asociados",
        "Lluvia mm",
        "S antecedente %",
        "Rango lluvia",
        "Rango S",
        "Ambas ≥ 75",
        "Ambas ≥ 90",
        "Días de referencia mensual",
        "Mediana mensual mm",
        "Mediana mensual S %",
        "Diferencia mm",
        "Diferencia S pp",
        "Ambas altas en referencia mensual %",
    ],
    [
        [
            r.st,
            r.date,
            src[r.src],
            r.ids,
            r.rain,
            r.sat,
            r.rp,
            r.rs,
            r.quarter,
            r.top,
            int(r.nref),
            r.medP,
            r.medS,
            r.deltaP,
            r.deltaS,
            r.jointref,
        ]
        for r in hits.sort_values(key).itertuples()
    ],
    widths=[18, 16, 17, 36] + [17] * 12,
    freeze="D2",
)
sheet(
    "Pares de lluvia",
    [
        "Estación",
        "Fecha",
        "S antecedente %",
        "Pluviómetro mm",
        "MRMS mm",
        "MRMS menos pluviómetro mm",
        "Diferencia absoluta mm",
    ],
    u.loc[u.hit, ["st", "date", "sat", "p", "m", "dif", "abs"]].values.tolist(),
    freeze="C2",
)
sheet(
    "Series por estación",
    [
        "Estación",
        "Fuente",
        "Días previos",
        "Series únicas completas",
        "De septiembre de 2022",
        "Mediana previa mm",
        "Mediana día 0 mm",
        "Mediana S día 0 %",
        "Cambio mediano S pp",
        "Series con aumento S",
    ],
    [linestats(st, k, n) for st in stns for k in src for n in [7, 14]],
    freeze="D2",
)
cols = [
    "st",
    "date",
    "s0",
    "p0",
    "m0",
    "p7",
    "pold",
    "p14",
    "m7",
    "mold",
    "m14",
    "s_ini7",
    "s_ini14",
    "ds7",
    "ds14",
    "p3",
    "m3",
    "p1",
    "m1",
    "pmax7",
    "mmax7",
    "pn7",
    "mn7",
    "sn7",
    "pn14",
    "mn14",
    "sn14",
    "pok7",
    "mok7",
    "sok7",
    "any7",
    "both7",
    "pok14",
    "mok14",
    "sok14",
    "any14",
    "both14",
]
head = (
    [
        "Estación",
        "Día 0",
        "S día 0 %",
        "P día 0 mm",
        "M día 0 mm",
        "P 7 días mm",
        "P días 14 a 8 antes mm",
        "P 14 días mm",
        "M 7 días mm",
        "M días 14 a 8 antes mm",
        "M 14 días mm",
        "S 7 días antes %",
        "S 14 días antes %",
        "Cambio S 7 días pp",
        "Cambio S 14 días pp",
        "P 3 días mm",
        "M 3 días mm",
        "P víspera mm",
        "M víspera mm",
        "Máx. diario P 7 días mm",
        "Máx. diario M 7 días mm",
    ]
    + [f"Días con {k} de {n} previos" for n in [7, 14] for k in ["P", "M", "S"]]
    + [
        f"{k} completa {n} + día 0"
        for n in [7, 14]
        for k in ["P", "M", "S", "S y al menos una fuente", "S y ambas fuentes"]
    ]
)
sheet(
    "200 reportes",
    ["ID", "Distancia km", "Ubicación MRMS"] + head,
    cases[["id", "km", "radar"] + cols].values.tolist(),
    widths=[12, 15, 29, 19, 16] + [17] * (len(cols) - 2),
    freeze="F2",
)
grouped = cases[cases.st.ne("")].groupby(key).id.agg(", ".join)
uniq = c.copy()
uniq["ids"] = grouped.reindex(pd.MultiIndex.from_frame(uniq[key])).values
sheet(
    "Ventanas únicas",
    ["ID asociados"] + head,
    uniq[["ids"] + cols].values.tolist(),
    widths=[38, 19, 16] + [17] * (len(cols) - 2),
    freeze="D2",
)
v = d.pivot(
    index=key + ["period", "hit", "sat"], columns="src", values="rain"
).reset_index()
assert len(v) == len(d) - len(u)
sheet(
    "Todos los puntos",
    [
        "Estación",
        "Fecha",
        "Periodo",
        "Día con reporte",
        "S antecedente %",
        "Pluviómetro mm",
        "MRMS mm",
    ],
    v[["st", "date", "period", "hit", "sat", "p", "m"]].values.tolist(),
    widths=[20, 17, 16, 18, 20, 20, 18],
    freeze="C2",
)
file = out / "Datos_del_analisis.xlsx"
wb.save(file)
ck = load_workbook(file, read_only=True, data_only=True)
print([(sh.title, sh.max_row) for sh in ck])
assert (
    ck["200 reportes"].max_row == 201
    and ck["Puntos rojos"].max_row == 173
    and ck["Ventanas únicas"].max_row == 116
)
