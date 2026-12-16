from layout import *

pg(
    "Síntesis",
    "Lluvia, saturación y deslaves",
    "Lectura conjunta de las 36 gráficas de dispersión y las 400 series de 7 y 14 días. Los 200 reportes abarcan del 8 de agosto de 2020 al 27 de noviembre de 2023.",
)
sub(150, "¿Dónde se concentran los días con deslave?")
para(
    177,
    "En la parte más húmeda de la distribución de cada estación. En 70 de los 87 días con reporte y pluviómetro, la saturación antecedente alcanzó el cuarto superior local. La lluvia alcanzó ese nivel en 57 días. Ambas coincidieron en 47. Los demás puntos rojos muestran por qué conviene mirar también los días previos.",
)
tx(
    39,
    259,
    "Porcentaje de días con lluvia y saturación en el cuarto superior local",
    10,
    ink,
    True,
)
for j, (lab, vals) in enumerate(
    [
        ("Pluviómetro", [(47 / 87, "47 de 87"), (554 / 7176, "554 de 7.176")]),
        ("MRMS", [(46 / 85, "46 de 85"), (499 / 6614, "499 de 6.614")]),
    ]
):
    yy = 292 + 79 * j
    tx(39, yy + 12, lab, 10, ink, True)
    for l, (v, t) in enumerate(vals):
        color = [red, blue][l]
        yt = yy + 23 * l
        box(141, yt, 280, 14, "#eaf0f1")
        box(141, yt, v * 280, 14, color)
        tx(430, yt + 1, fmt(v * 100) + " %", 9.3, color, True)
        tx(581, yt + 1, t, 9, muted, ha="right")
tx(141, 436, "■  Con reporte", 9, red, True)
tx(251, 436, "■  Sin reporte asociado durante el inventario", 9, blue, True)
para(
    461,
    "La comparación usa las 13 estaciones con puntos rojos. Cada estación tiene su propia referencia. Un 54 % describe la proporción de días reportados con ambas variables altas. Para estimar la probabilidad de deslave haría falta conocer también los eventos que quedaron fuera del inventario.",
    sz=9.6,
    c=muted,
)
sub(542, "¿Qué aportan las dos ventanas?")
para(
    568,
    "En 74 series distintas con pluviómetro y 14 días completos, la lluvia acumulada se relacionó más estrechamente con el cambio de saturación a 7 días que a 14. La quincena muestra episodios anteriores que una semana puede ocultar. En 53 de las 74 series, algún día de la última semana fue más lluvioso que el propio día del reporte.",
)
note(
    666,
    "Ruta de lectura",
    "Las páginas 2 a 5 explican las nubes de puntos y las fuentes de lluvia. Las páginas 6 a 10 analizan las series, los ejemplos y el peso de septiembre de 2022. Las fichas de las páginas 11 a 28 permiten revisar cada estación en orden alfabético.",
    91,
)
end()
pg(
    "Dispersión  /  lectura",
    "Qué representa un punto",
    "Maricao permite ver los tres grupos de datos. Los dos paneles usan la misma escala. Un punto se desplaza hacia la derecha cuando aumenta la saturación y hacia arriba cuando llueve más.",
)
legend(143)
scatter("Maricao", 193, 157)
sub(407, "Cómo leer el rombo del 19 de septiembre de 2022")
para(
    433,
    "En Maricao, los casos 67 y 69 corresponden al mismo día y comparten un solo rombo. La saturación media antecedente fue de 79,2 %. La lluvia alcanzó 86,2 mm en el pluviómetro y 65,3 mm en MRMS. El punto se encuentra por encima del 99 % de los días azules en ambas variables y fuentes.",
)
table(
    513,
    ["Medición del caso 67", "Dispersión de 24 h", "Serie del día 0"],
    [
        ["Saturación relativa", "79,2 %", "84,8 %"],
        ["Pluviómetro", "86,2 mm", "82,8 mm"],
        ["MRMS", "65,3 mm", "63,2 mm"],
    ],
    [225, 166, 151],
    rh=23,
)
para(
    625,
    "La dispersión promedia la saturación durante las 24 h que terminan a las 23:00 del día anterior. La lluvia abarca las siguientes 24 h, hasta las 23:00 del día reportado. Las líneas usan la lectura de suelo de las 00:00 y la lluvia del día calendario local. La diferencia de horario modifica las cifras cuando llueve cerca del corte.",
    sz=10,
)
para(
    716,
    "El azul significa que no se vinculó un reporte a esa estación y fecha. El dorado muestra días posteriores al cierre del inventario, cuando se desconoce qué deslaves ocurrieron.",
    sz=9.6,
    c=muted,
)
end()
pg(
    "Dispersión  /  posición local",
    "Qué tan inusuales fueron las condiciones",
    "Los porcentajes de saturación cambian entre estaciones. Para ubicar los rombos, cada variable se ordenó respecto de los puntos azules de su misma estación y fuente.",
)
table(
    151,
    ["Posición del día reportado", "Pluviómetro", "MRMS"],
    [
        ["Lluvia alta y saturación alta", "47 de 87", "46 de 85"],
        ["Solo saturación alta", "23 de 87", "21 de 85"],
        ["Solo lluvia alta", "10 de 87", "11 de 85"],
        ["Ambas debajo del percentil 75", "7 de 87", "7 de 85"],
    ],
    [312, 118, 112],
    rh=24,
    em=(1,),
)
para(
    287,
    "«Alta» significa un rango local de al menos 75 sobre 100. Se contó la proporción de valores menores y la mitad de los empates. Los cuatro grupos se excluyen entre sí. Con un corte más exigente, en el percentil 90 de ambas variables quedaron 21 de 87 días y 19 de 85, respectivamente.",
    sz=10,
)
sub(370, "El mismo porcentaje tiene significados locales distintos")
para(
    397,
    "En Utuado, la mediana de saturación de los puntos azules con pluviómetro fue de 26,4 %. En los días con reporte subió a 50,2 %. Los seis rombos estuvieron en el cuarto superior local. En San Lorenzo, la referencia azul ya era de 95,9 % y la mediana roja llegó a 98,1 %. Allí, pequeños cambios pueden corresponder a posiciones altas en la distribución.",
)
para(
    492,
    "De los 87 rombos con pluviómetro, solo 16 alcanzaron 90 % de saturación, aunque 70 estuvieron en el cuarto superior de su propia estación. Un corte fijo de 90 % perdería gran parte de las condiciones localmente húmedas.",
)
sub(567, "Al comparar dentro del mismo mes")
para(
    594,
    "Para cada rombo se tomaron los días azules de la misma estación, fuente, mes y año. En promedio, ambas variables fueron altas en 27,3 % de esos días con pluviómetro y 24,1 % con MRMS. La diferencia frente al 54 % de los rombos se reduce respecto a la comparación general, pero persiste.",
)
note(
    685,
    "Interpretación",
    "Los reportes se agrupan en periodos húmedos. Al comparar días del mismo mes también se comparten tormentas y condiciones del suelo. Las diferencias son descriptivas y no identifican por sí mismas una causa.",
    80,
)
end()
pg(
    "Distribución  /  periodos",
    "Del primer registro al último",
    "Para comparar periodos se usan solo días con ambas fuentes y saturación. Cada celda muestra el valor durante el inventario y después de su cierre. La lluvia se resume con el percentil 90, que describe la parte alta de la distribución.",
)


def pair(st, f, n=1):
    return "  →  ".join(fmt(q.loc[st, f], n) for q in (during, after))


table(
    164,
    ["Estación", "Días comunes", "S mediana %", "P90 pluv. mm", "P90 MRMS mm"],
    [
        [st, pair(st, "n", 0), pair(st, "S"), pair(st, "P90"), pair(st, "M90")]
        for st in stns
    ],
    [115, 106, 107, 106, 108],
    rh=20,
    fs=8.9,
)
para(
    557,
    "En 11 de las 15 estaciones con datos comparables aumentó la mediana de saturación. Utuado pasó de 26,7 a 49,4 % y San Lorenzo de 96,0 a 96,4 %. En Toro Negro subió la mediana de saturación mientras disminuyó el percentil 90 de lluvia en ambas fuentes.",
)
para(
    638,
    "Los archivos empiezan entre mayo de 2021 y julio de 2024. El inventario ya estaba abierto al comenzar la red. Añasco, Orocovis y Yabucoa solo tienen puntos posteriores. Los archivos terminan el 3 de septiembre de 2025, con un día parcial. La última fecha utilizable depende de las mediciones válidas de cada estación.",
    sz=9.8,
)
para(
    725,
    "Las duraciones, los meses disponibles y la configuración de las sondas pueden variar. Las diferencias entre periodos no bastan para atribuir una tendencia climática ni un cambio en la frecuencia de deslaves.",
    sz=9.3,
    c=muted,
)
end()
pg(
    "Dispersión  /  precipitación",
    "Dónde difieren el pluviómetro y MRMS",
    "En las 18 estaciones hubo 151 combinaciones de estación y fecha con reporte. De ellas, 77 tienen ambas fuentes, 10 solo pluviómetro, 8 solo MRMS y 56 carecen de un par válido de lluvia y suelo.",
)
sub(151, "Comparación de los 77 días comunes")
ax = axat(84, 202, 222, 209)
q = u[u.hit]
ax.plot([0, 500], [0, 500], color=muted, ls="--", lw=0.85)
ax.scatter(q.p, q.m, s=20, c=teal, alpha=0.76, edgecolors="white", linewidths=0.4)
ax.set(xlim=(-10, 510), ylim=(-10, 510), xlabel="Pluviómetro (mm)", ylabel="MRMS (mm)")
ax.set_xticks(range(0, 501, 100))
ax.set_yticks(range(0, 501, 100))
for st, dx, dy in [("Toro Negro", -41, -17), ("Barranquitas", 5, -13)]:
    r = q[(q.st == st) & (q.date == "2022-09-18")].iloc[0]
    ax.scatter(r.p, r.m, c=red, s=24)
    ax.annotate(
        st,
        (r.p, r.m),
        xytext=(dx, dy),
        textcoords="offset points",
        color=red,
        fontsize=8,
    )
para(
    198,
    "Cada punto compara las dos mediciones de lluvia para la misma estación y fecha. Sobre la diagonal, MRMS estima más lluvia. Debajo, el pluviómetro registra más.",
    331,
    248,
    10,
)
para(
    304,
    "La diferencia absoluta mediana fue de 2,9 mm. En 13 de 77 pares superó 20 mm. MRMS fue mayor en 47 pares. El orden de los días por cantidad de lluvia fue parecido entre fuentes (Spearman 0,96).",
    331,
    248,
    10,
)
sub(473, "Dos ejemplos del 18 de septiembre de 2022")
table(
    502,
    ["Estación", "Pluviómetro", "MRMS", "MRMS − pluviómetro"],
    [
        ["Toro Negro", "295,7 mm", "478,0 mm", "+182,3 mm"],
        ["Barranquitas", "321,0 mm", "263,3 mm", "−57,7 mm"],
    ],
    [132, 117, 109, 184],
    rh=24,
)
para(
    594,
    "El pluviómetro mide en un punto y MRMS estima la lluvia de la celda cercana a la estación. Las discrepancias pueden tener distinto signo el mismo día. Las gráficas permiten medir su tamaño. Para atribuirlas a un instrumento haría falta una verificación adicional.",
)
note(
    686,
    "Por qué faltan rombos",
    "De las 56 fechas sin punto en ninguna fuente, 46 corresponden a estaciones aún sin instalar según el inventario o la tabla de instalación. Las otras 10 tienen problemas de cobertura, incluidas cinco fechas sin saturación suficiente en Adjuntas.",
    83,
)
end()

pg(
    "Series temporales  /  cobertura",
    "Cuántas trayectorias se pueden comparar",
    "Cada reporte conserva su gráfica. Para resumir la evolución del suelo, una estación con varios reportes el mismo día aporta una sola trayectoria. Una serie completa tiene 8 o 15 fechas, incluido el día 0.",
)
table(
    151,
    ["Mediciones completas", "Reportes", "Series distintas", "Fechas", "Estaciones"],
    [
        ["7 días · pluviómetro y suelo", 104, 77, 49, 11],
        ["7 días · MRMS y suelo", 74, 52, 28, 12],
        ["7 días · alguna fuente y suelo", 111, 84, 52, 12],
        ["7 días · ambas fuentes y suelo", 67, 45, 25, 10],
        ["14 días · pluviómetro y suelo", 98, 74, 46, 11],
        ["14 días · MRMS y suelo", 51, 34, 14, 11],
        ["14 días · alguna fuente y suelo", 105, 81, 49, 12],
        ["14 días · ambas fuentes y suelo", 44, 27, 11, 9],
    ],
    [216, 78, 102, 69, 77],
    rh=23,
    fs=9.1,
    em=(3, 7),
)
para(
    376,
    "«Alguna fuente» exige la misma fuente de lluvia durante toda la ventana. Un caso que reúne ambas fuentes también cuenta en el grupo de cada una. Por eso las filas se superponen. En el día 0 aislado hay 115 reportes comparables, equivalentes a 86 combinaciones de estación y fecha.",
)
sub(465, "Por qué las series y los rombos tienen totales distintos")
para(
    494,
    "En la dispersión, un reporte puede vincularse a varias estaciones dentro de 10 km. Los 147 reportes con estación generan 188 vínculos y, al agruparlos, 151 días por estación. Se pueden dibujar 95 de ellos en al menos una fuente, repartidos en 53 fechas. En las líneas se conserva una estación de referencia por reporte, según disponibilidad y cercanía.",
)
para(
    588,
    "Los otros 53 reportes usan únicamente MRMS en las coordenadas del deslave. Hay 38 con lluvia completa en la ventana de 7 días y 32 en la de 14. Ayudan a estudiar la lluvia, pero carecen de una curva de suelo para hacer la comparación conjunta.",
)
note(
    680,
    "Cómo leer los huecos",
    "Cada total diario requiere 288 lecturas del pluviómetro o 24 horas de MRMS. La dispersión necesita al menos 260 de 288 lecturas del suelo. En las líneas se exige la lectura de medianoche. Un hueco indica falta de datos válidos. El cero indica una medición válida sin lluvia.",
    89,
)
end()
pg(
    "Series temporales  /  evolución",
    "Qué cambió antes del deslave",
    "Estas dos curvas resumen las mismas 74 series completas de pluviómetro y suelo. Cada punto muestra la mediana de una fecha relativa. El sombreado abarca la mitad central de las observaciones.",
)
g = cohort()
data = a[a.id.isin(g.id)]
for j, (v, lab, co) in enumerate(
    [
        ("p", "Precipitación diaria del pluviómetro (mm)", blue),
        ("s", "Saturación a las 00:00 (%)", orange),
    ]
):
    y = 184 + j * 160
    tx(39, y - 24, lab, 10, co, True)
    ax = axat(72, y, 490, 106)
    ss = data.groupby("day")[v].quantile([0.25, 0.5, 0.75]).unstack()
    ax.fill_between(ss.index, ss[0.25], ss[0.75], color=co, alpha=0.13)
    ax.plot(ss.index, ss[0.5], color=co, marker="o", lw=1.6, ms=3.5)
    ax.set_xticks(range(-14, 1))
    ax.set_xticklabels(["Día 0" if x == 0 else str(abs(x)) for x in range(-14, 1)])
    ax.set_xlim(-14.2, 0.25)
    ax.set_ylim((0, 52) if j == 0 else (48, 100))
    ax.axvline(-7, ls=":", lw=1, color=muted)
    ax.axvline(0, ls=":", lw=1, color=red)
    ax.yaxis.set_major_locator(MaxNLocator(5))
tx(318, 475, "Días de anticipación al reporte", 9, muted, ha="center")
sub(508, "Una semana más lluviosa en 41 de 74 series")
para(
    536,
    "La mediana de los acumulados pasó de 79,5 mm en la primera semana a 105,3 mm en la última. La mediana de los 14 días fue de 231,0 mm. Cada total se calcula primero por serie. Sumar las medianas de la curva diaria daría un valor diferente.",
)
para(
    611,
    "En 53 de las 74 series, la saturación al comienzo del día 0 superó la de 14 días antes. En 20 bajó y en una quedó igual. Frente a 7 días antes, subió en 45, bajó en 26 y quedó igual en tres. El cambio mediano fue de +1,94 y +0,93 puntos porcentuales, respectivamente.",
)
para(
    702,
    "Los acumulados previos excluyen el día 0. Como se desconoce la hora del deslave, la lluvia completa de ese día puede incluir precipitación posterior. La lectura de suelo de las 00:00 precede al resto de la lluvia de esa misma fecha.",
    sz=9.7,
    c=muted,
)
end()
pg(
    "Series temporales  /  relación",
    "Lluvia previa y cambio de saturación",
    "Cada punto representa una estación y una fecha con serie completa. El eje vertical mide cuánto cambió la saturación entre el comienzo de la ventana y las 00:00 del día 0. Bajo la línea horizontal, la saturación disminuyó.",
)
for j, n in enumerate(["7", "14"]):
    x = 77 + j * 274
    tx(x, 162, n + " días previos", 11, ink, True)
    ax = axat(x, 190, 222, 157)
    ax.axhline(0, color=muted, lw=0.9)
    for mask, co in [(sep(g), gold), (~sep(g), blue)]:
        ax.scatter(
            g.loc[mask, "p" + n],
            g.loc[mask, "ds" + n],
            s=17,
            c=co,
            alpha=0.8,
            edgecolor="white",
            linewidth=0.3,
        )
    ax.set_ylim(-24, 38)
    ax.set_xlim(-20, 850)
    ax.set_xticks([0, 200, 400, 600, 800])
    ax.set_xlabel("Lluvia acumulada (mm)")
    if j == 0:
        ax.set_ylabel("Cambio de saturación (pp)")
tx(135, 389, "●  Septiembre de 2022", 9, gold, True)
tx(312, 389, "●  Resto del inventario", 9, blue, True)
table(
    422,
    ["Correlación de Spearman", "Series", "7 días", "14 días"],
    [
        ["Pluviómetro, todas las fechas", "74", "0,66", "0,29"],
        ["Pluviómetro, sin septiembre de 2022", "35", "0,75", "0,30"],
        ["MRMS, todas las fechas", "34", "0,62", "0,23"],
        ["Pluviómetro, fechas comunes con MRMS", "27", "0,71", "0,40"],
        ["MRMS, fechas comunes con pluviómetro", "27", "0,61", "0,25"],
    ],
    [298, 76, 84, 84],
    rh=22,
)
para(
    574,
    "La correlación de Spearman compara el orden de las series por lluvia y por cambio de saturación. Un valor cercano a 1 indica que los acumulados mayores tienden a coincidir con aumentos mayores. Cada fila conserva las mismas series en ambas ventanas.",
)
para(
    654,
    "La relación es más clara en la semana reciente. En la quincena, un aumento temprano y un descenso posterior pueden compensarse. Además, una sonda cercana a su máximo tiene poco margen para subir. Las correlaciones describen los casos registrados y no miden la capacidad de anticipar un deslave.",
    sz=10,
)
end()
pg(
    "Series temporales  /  ejemplos",
    "Tres formas de llegar al día 0",
    "La fecha en negrita marca el reporte. En cada ejemplo, la escala de lluvia se adapta a la magnitud observada y la escala de saturación abarca de 0 a 100 %. Las líneas se interrumpen cuando faltan datos.",
)
examples = [
    (
        "77",
        7,
        "Cayey · 19 sep 2022",
        "El 18 de septiembre se midieron 493,8 mm. Entre las dos medianoches, la saturación pasó de 77,8 a 98,0 %. El ascenso se aprecia al comparar la lluvia con la lectura siguiente.",
    ),
    (
        "119",
        7,
        "San Lorenzo · 25 sep 2022",
        "La última semana sumó 454,2 mm y el día 0 registró 0 mm. La sonda ya estaba cerca de su máximo y osciló entre 98,3 y 99,1 %. La línea casi horizontal coexistió con lluvias intensas.",
    ),
    (
        "27",
        14,
        "Utuado · 11 jun 2022",
        "La saturación pasó de 28,5 a 63,8 % en la primera semana y descendió a 44,6 % al día 0. La lectura final queda 16,1 puntos por encima del inicio de la quincena y 19,2 por debajo del inicio de la última semana.",
    ),
]
for j, (ID, n, title, body) in enumerate(examples):
    y = 143 + 211 * j
    tx(39, y, "Deslave " + ID + "  ·  " + title, 12, ink, True)
    linecase(ID, n, y + 43, 92)
    para(y + 158, body, sz=9.25, c=muted, lh=1.36)
end()
pg(
    "Interpretación  /  sensibilidad",
    "Cuánto pesa septiembre de 2022",
    "En ese mes se documentaron 94 de los 200 reportes. Los deslaves cercanos en el tiempo comparten parte de la lluvia acumulada. Agrupar por estación y fecha elimina duplicados exactos, pero aún quedan ventanas que se superponen.",
)
table(
    168,
    ["Medida", "Todas las fechas", "Sin sep. 2022"],
    [
        [
            "Rombos altos en ambas variables · pluviómetro",
            "47 de 87 (54,0 %)",
            "22 de 42 (52,4 %)",
        ],
        [
            "Rombos altos en ambas variables · MRMS",
            "46 de 85 (54,1 %)",
            "23 de 43 (53,5 %)",
        ],
        ["Mediana de 7 días · pluviómetro", "103,4 mm  (77)", "64,2 mm  (36)"],
        ["Mediana de 14 días · pluviómetro", "231,0 mm  (74)", "139,8 mm  (35)"],
        ["Mediana de 7 días · MRMS", "178,6 mm  (52)", "87,5 mm  (21)"],
        ["Mediana de 14 días · MRMS", "357,5 mm  (34)", "83,5 mm  (6)"],
    ],
    [274, 134, 134],
    rh=25,
    fs=9,
)
para(
    357,
    "Los rangos de referencia se mantienen fijos. La proporción de rombos altos en ambas variables cambia poco al retirar septiembre. En contraste, los acumulados previos bajan mucho. De las 34 series de MRMS a 14 días, solo seis corresponden a otros meses.",
    sz=10,
)
sub(439, "Comparar las fuentes en las mismas fechas")
para(
    468,
    "Al restringir la comparación a las 27 trayectorias de 14 días que tienen las tres series completas, la mediana acumulada es de 343,2 mm para el pluviómetro y 351,1 mm para MRMS. En 23 de esas 27 trayectorias el reporte ocurrió en septiembre de 2022. La diferencia entre las muestras completas de cada fuente refleja en parte qué fechas quedaron disponibles.",
)
sub(573, "Qué puede concluirse")
para(
    600,
    "En esta muestra, un suelo húmedo respecto a su propia historia aparece con frecuencia junto a lluvia elevada. Para distinguir un aumento reciente de una condición persistente o de un descenso, conviene observar la semana y luego ampliar la vista a los 14 días. La ubicación del deslave puede estar hasta a 10 km de la sonda.",
)
para(
    691,
    "La saturación se expresa como 100 × contenido volumétrico de agua / máximo válido del canal profundo. El máximo observado en las series de los 200 casos es 99,77 %. La dispersión histórica de Yauco sí registra 100 % en dos días. Alcanzar el máximo de la sonda no demuestra que todos los poros estuvieran llenos de agua.",
    sz=9.7,
    c=muted,
)
end()

interpret = {
    "Adjuntas": "La sonda de suelo dejó sin posición a cinco de las nueve fechas reportadas. En tres de las cuatro restantes, la saturación antecedente quedó en el cuarto superior local con ambas fuentes. La mediana roja de 82,8 % se compara con 76,9 % en los días azules del pluviómetro.",
    "Añasco": "Los 13 días con reportes cercanos preceden al inicio del archivo procesado. La tabla de instalación y la nota del caso 212 discrepan, pero falta una serie local para octubre de 2023. La nube dorada describe condiciones posteriores, con una mediana común de saturación de 94,3 %.",
    "Barranquitas": "Se agruparon las dos variantes del nombre de la estación. El 2 de agosto de 2023 aparece solo con MRMS. En siete fechas comunes, la diferencia absoluta mediana de lluvia fue de 2,3 mm. El 18 de septiembre de 2022 alcanzó 57,7 mm.",
    "Cayey": "Siete de ocho rombos con pluviómetro están en el cuarto superior de saturación. El alto acumulado previo refleja el peso de septiembre de 2022. En el caso 77, la sonda pasó de 77,8 a 98,0 % de una medianoche a la siguiente.",
    "Ciales": "Los seis rombos de pluviómetro incluyen tanto días de lluvia intensa como días sin lluvia local. En el caso 102, la semana anterior sumó 240,2 mm y el día del reporte registró 0 mm. Consultar la semana permite distinguir ese caso de un periodo seco.",
    "Lares": "Ocho de diez rombos del pluviómetro se ubican en el cuarto superior de ambas variables. La saturación antecedente mediana de los reportes fue de 89,5 %, frente a 71,3 % en los días azules. En la última semana también hubo trayectorias en descenso.",
    "Maricao": "Es la estación con más días reportados representados. Diez de 16 rombos con pluviómetro y ocho de 13 con radar presentan ambas variables altas. La mediana del cambio de saturación en la quincena es pequeña pese a que algunos casos tuvieron aumentos rápidos.",
    "Maunabo": "Los cuatro rombos con pluviómetro y los seis con radar alcanzan el cuarto superior de lluvia. En cuatro fechas comunes, la mediana de MRMS menos pluviómetro fue de +12,3 mm. La muestra local es pequeña y el contraste depende de la fuente.",
    "Mayagüez": "Los diez días con reportes cercanos ocurrieron antes del primer dato local de marzo de 2023. Los puntos azules corresponden a meses posteriores a esos reportes, aún dentro del inventario. El último par válido de lluvia y suelo es del 17 de agosto de 2025.",
    "Naguabo": "Solo una fecha tiene ambas fuentes en dispersión. Ese rombo con pluviómetro registró 81,0 mm y 76,3 % de saturación. MRMS añade otras tres fechas. El cambio entre las dos nubes rojas refleja principalmente qué días son observables.",
    "Naranjito": "Solo uno de nueve rombos por fuente reúne ambas variables altas. Con pluviómetro, seis de nueve muestran saturación alta y tres de nueve lluvia alta. El caso 134 acumuló 230,0 mm en la primera semana y solo 2,8 mm en la última.",
    "Orocovis": "La estación comenzó a medir después del cierre del inventario. El recuento conserva las asociaciones originales del Apéndice B. Las proximidades calculadas retrospectivamente quedan fuera del recuento. La nube dorada resume la distribución observada desde 2024.",
    "Ponce": "Los 11 reportes cercanos se agrupan en ocho fechas entre agosto y noviembre de 2022. La estación comenzó a medir en marzo de 2023. Hay días con mediciones dentro del inventario, pero la serie local empieza después de los ocho días documentados.",
    "San Lorenzo": "El centro de la nube azul con pluviómetro se sitúa en 95,9 % de saturación. La mediana roja es 98,1 %. En una escala de 0 a 100 %, esta diferencia se ve pequeña. El caso 119 permite distinguir la persistencia de humedad de un ascenso brusco.",
    "Toro Negro": "Los ocho rombos de cada fuente alcanzan el cuarto superior de saturación. En seis también es alta la lluvia. El 18 de septiembre de 2022, MRMS superó al pluviómetro en 182,3 mm, la mayor diferencia absoluta de los 77 pares reportados.",
    "Utuado": "Los seis rombos con pluviómetro alcanzan el cuarto superior local de saturación pese a una mediana roja de 50,2 %. La mediana en días comunes cambió de 26,7 a 49,4 % entre periodos. La referencia temporal influye mucho en la interpretación de esta estación.",
    "Yabucoa": "Las cinco fechas con reporte son anteriores al comienzo del archivo local, en diciembre de 2023. La mediana de saturación de los días posteriores con ambas fuentes es 72,8 %. La distribución caracteriza la estación después del inventario.",
    "Yauco": "De seis fechas reportadas, cinco preceden a la instalación. El único rombo, del 18 de abril de 2023, registra 57,9 % de saturación. El caso 197 usa Adjuntas en las líneas. Los dos puntos al 100 % del 31 de enero y 1 de febrero de 2023 son días sin reporte asociado.",
}
for st in stns:
    item = b.loc[st]
    q = d[d.st == st]
    ev = e[e.st == st]
    ng = len(ev)
    nrep = int(ev.n.sum())
    nr = q[q.hit].date.nunique()
    pg("Ficha de estación", st)
    tx(
        39,
        95,
        f"Archivo local del {datestr(item.start)} al {datestr(item.end)}   ·   Último punto válido el {datestr(q.date.max())}",
        9.4,
        muted,
    )
    tx(
        39,
        115,
        f"Reportes cercanos  {nrep}     /     Fechas asociadas  {ng}     /     Fechas con al menos una fuente y suelo  {nr}",
        9.4,
        ink,
        True,
    )
    legend(142)
    scatter(st, 189, 133)
    rows = []
    for k in src:
        rr = summary_station(st, k)
        rows.append(
            [
                src[k],
                rr[6],
                rr[7],
                rr[8],
                fmt(rr[11]),
                fmt(rr[12]),
                str(rr[15]) + " de " + str(rr[7]) if rr[7] else "—",
            ]
        )
    table(
        368,
        [
            "Fuente",
            "Azules",
            "Rojos",
            "Dorados",
            "Lluvia roja mm",
            "S roja %",
            "Ambas altas",
        ],
        rows,
        [103, 54, 51, 64, 103, 66, 101],
        rh=21,
        fs=8.7,
    )
    para(
        439,
        "Las columnas de lluvia y saturación (S) muestran medianas de los rombos. «Ambas altas» indica que las dos variables alcanzaron el cuarto superior de su distribución azul local.",
        sz=8.8,
        c=muted,
    )
    sub(479, "Lectura de la estación")
    bot = para(504, interpret[st], sz=9.9)
    if bot > 591:
        print("body", st, bot)
    sub(596, "Series completas por fecha de reporte")
    rows = []
    for k in src:
        parts = []
        for n in [7, 14]:
            line = linestats(st, k, n)
            parts.extend([line[3], fmt(line[5]), fmt(line[8], 2, True)])
        rows.append([src[k]] + parts)
    table(
        624,
        [
            "Fuente",
            "N 7 d",
            "mm en 7 d",
            "ΔS 7 d (pp)",
            "N 14 d",
            "mm en 14 d",
            "ΔS 14 d (pp)",
        ],
        rows,
        [100, 50, 77, 85, 55, 86, 89],
        rh=22,
        fs=8.8,
    )
    if not sum(r[1] + r[4] for r in rows):
        msg = "Esta estación no tiene series completas de lluvia y saturación en las gráficas por caso. El recuento considera solo la estación elegida en cada serie. El guion indica que falta una muestra para calcular la mediana."
    else:
        msg = "N cuenta fechas distintas con la fuente y el suelo completos hasta el día 0. Se muestran las medianas de lluvia previa y del cambio de saturación (ΔS) en puntos porcentuales. Los grupos de 7 y 14 días pueden tener fechas distintas."
    para(706, msg, sz=9.35, c=muted)
    end()
assert pdf.get_pagecount() == 28
pdf.close()
