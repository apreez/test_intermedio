
import streamlit as st
import pandas as pd
from datetime import datetime
from supabase import create_client, Client

# ============================================================
# CONFIGURACIÓN GENERAL
# ============================================================

st.set_page_config(
    page_title="Diagnóstico Excel + Power BI Intermedio",
    page_icon="📊",
    layout="wide"
)

# En Streamlit Cloud estos valores se configuran en Settings > Secrets.
SUPABASE_URL = st.secrets["SUPABASE_URL"]
SUPABASE_KEY = st.secrets["SUPABASE_KEY"]
ADMIN_PASSWORD = st.secrets.get("ADMIN_PASSWORD", "verisure_admin")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# ============================================================
# BANCO DE PREGUNTAS
# ============================================================

QUESTIONS = [
    {
        "id": "q1",
        "bloque": "Excel: estructura y limpieza",
        "question": "¿Cuál de estas estructuras es la más recomendable para trabajar datos en Excel?",
        "options": [
            "Una tabla con encabezados claros y una fila por registro",
            "Una hoja con títulos mezclados, subtotales y celdas combinadas",
            "Una tabla con varias filas de encabezado",
            "Una hoja con gráficos encima de los datos"
        ],
        "answer": "Una tabla con encabezados claros y una fila por registro",
        "points": 5,
        "topic": "Buenas prácticas de datos"
    },
    {
        "id": "q2",
        "bloque": "Excel: estructura y limpieza",
        "question": "En una base de facturación, ¿qué columna usarías normalmente para cruzar con una base de clientes?",
        "options": ["Nombre del cliente", "Segmento", "ID_Cliente", "Monto"],
        "answer": "ID_Cliente",
        "points": 5,
        "topic": "Claves de cruce"
    },
    {
        "id": "q3",
        "bloque": "Excel: estructura y limpieza",
        "question": 'Tienes un código de región escrito como " reg13 ". ¿Qué combinación ayuda a dejarlo como "REG13"?',
        "options": ["SUMA + PROMEDIO", "ESPACIOS + MAYUSC", "CONTAR + MINUSC", "BUSCARX + GRÁFICO"],
        "answer": "ESPACIOS + MAYUSC",
        "points": 5,
        "topic": "Limpieza de texto"
    },
    {
        "id": "q4",
        "bloque": "Excel: estructura y limpieza",
        "question": 'Tienes un monto como texto: "$ 25.000". ¿Cuál sería el proceso correcto para convertirlo a número?',
        "options": [
            "Cambiarle el color",
            "Usar filtros",
            "Quitar símbolo $, quitar puntos de miles y convertir a número",
            "Insertar una tabla dinámica"
        ],
        "answer": "Quitar símbolo $, quitar puntos de miles y convertir a número",
        "points": 5,
        "topic": "Limpieza de números"
    },
    {
        "id": "q5",
        "bloque": "Excel: fórmulas y cruces",
        "question": "¿Para qué sirve BUSCARX?",
        "options": [
            "Para crear gráficos automáticamente",
            "Para buscar un valor en una tabla y devolver un dato relacionado",
            "Para eliminar duplicados",
            "Para ordenar una tabla de mayor a menor"
        ],
        "answer": "Para buscar un valor en una tabla y devolver un dato relacionado",
        "points": 5,
        "topic": "Cruce de datos"
    },
    {
        "id": "q6",
        "bloque": "Excel: fórmulas y cruces",
        "question": "Si tienes una tabla Clientes y otra Facturación, ambas con ID_Cliente, ¿qué estás haciendo al traer el segmento del cliente hacia la facturación?",
        "options": [
            "Formateando una celda",
            "Cruzando datos mediante una clave común",
            "Eliminando datos duplicados",
            "Creando un gráfico"
        ],
        "answer": "Cruzando datos mediante una clave común",
        "points": 5,
        "topic": "Cruce de datos"
    },
    {
        "id": "q7",
        "bloque": "Excel: fórmulas y cruces",
        "question": "¿Qué función usarías para sumar ingresos de la región Metropolitana durante el periodo 2025-06?",
        "options": ["SUMA", "SUMAR.SI.CONJUNTO", "CONTAR", "PROMEDIO"],
        "answer": "SUMAR.SI.CONJUNTO",
        "points": 5,
        "topic": "KPIs con criterios"
    },
    {
        "id": "q8",
        "bloque": "Excel: fórmulas y cruces",
        "question": "¿Qué función usarías para contar cuántas facturas están pagadas en el segmento Pyme?",
        "options": ["CONTAR.SI.CONJUNTO", "SUMA", "BUSCARX", "NOMPROPIO"],
        "answer": "CONTAR.SI.CONJUNTO",
        "points": 5,
        "topic": "KPIs con criterios"
    },
    {
        "id": "q9",
        "bloque": "Excel: Power Query",
        "question": "¿Para qué sirve Power Query?",
        "options": [
            "Para diseñar logos",
            "Para limpiar, transformar y combinar datos de forma repetible",
            "Para proteger el archivo con contraseña",
            "Para enviar correos desde Excel"
        ],
        "answer": "Para limpiar, transformar y combinar datos de forma repetible",
        "points": 5,
        "topic": "Power Query"
    },
    {
        "id": "q10",
        "bloque": "Excel: Power Query",
        "question": "¿Cuál de estas tareas es típica de Power Query?",
        "options": [
            "Cambiar tipos de datos, quitar columnas y reemplazar valores",
            "Insertar una imagen",
            "Cambiar el fondo de Windows",
            "Escribir una fórmula en cada celda manualmente"
        ],
        "answer": "Cambiar tipos de datos, quitar columnas y reemplazar valores",
        "points": 5,
        "topic": "Power Query"
    },
    {
        "id": "q11",
        "bloque": "Excel: Power Query",
        "question": 'En Power Query, "Combinar consultas" se parece conceptualmente a:',
        "options": [
            "Crear un gráfico circular",
            "Hacer un cruce entre tablas, parecido a BUSCARX",
            "Cambiar el color de una tabla",
            "Ocultar una hoja"
        ],
        "answer": "Hacer un cruce entre tablas, parecido a BUSCARX",
        "points": 5,
        "topic": "Power Query / Cruce de datos"
    },
    {
        "id": "q12",
        "bloque": "Excel: Power Query",
        "question": "¿Cuál es la principal ventaja de usar Power Query en procesos repetitivos?",
        "options": [
            "Que hace los gráficos más grandes",
            "Que guarda pasos de transformación y permite actualizar el proceso",
            "Que evita usar archivos Excel",
            "Que reemplaza completamente Power BI"
        ],
        "answer": "Que guarda pasos de transformación y permite actualizar el proceso",
        "points": 5,
        "topic": "Automatización de limpieza"
    },
    {
        "id": "q13",
        "bloque": "Excel: tablas dinámicas y dashboard",
        "question": "¿Para qué sirve una tabla dinámica?",
        "options": [
            "Para resumir y analizar datos rápidamente",
            "Para dibujar formas",
            "Para cambiar el idioma de Excel",
            "Para enviar reuniones"
        ],
        "answer": "Para resumir y analizar datos rápidamente",
        "points": 5,
        "topic": "Tablas dinámicas"
    },
    {
        "id": "q14",
        "bloque": "Excel: tablas dinámicas y dashboard",
        "question": "En una tabla dinámica, si quieres ver ingresos por región, ¿dónde pondrías normalmente el campo Región?",
        "options": ["En Valores", "En Filas", "En Formato de número", "En Nombre del archivo"],
        "answer": "En Filas",
        "points": 5,
        "topic": "Tablas dinámicas"
    },
    {
        "id": "q15",
        "bloque": "Excel: tablas dinámicas y dashboard",
        "question": "¿Para qué sirve un segmentador de datos?",
        "options": [
            "Para filtrar visualmente una tabla dinámica o dashboard",
            "Para borrar datos",
            "Para cambiar la contraseña del archivo",
            "Para convertir texto a número"
        ],
        "answer": "Para filtrar visualmente una tabla dinámica o dashboard",
        "points": 5,
        "topic": "Segmentadores / Dashboard"
    },
    {
        "id": "q16",
        "bloque": "Power BI: modelo de datos",
        "question": "¿Cuál es el flujo general de trabajo en Power BI?",
        "options": [
            "Escribir texto, imprimir y cerrar",
            "Obtener datos, transformar, modelar, crear medidas y visualizar",
            "Crear una diapositiva y enviarla por correo",
            "Abrir Excel y copiar una imagen"
        ],
        "answer": "Obtener datos, transformar, modelar, crear medidas y visualizar",
        "points": 5,
        "topic": "Flujo Power BI"
    },
    {
        "id": "q17",
        "bloque": "Power BI: modelo de datos",
        "question": "En Power BI, ¿qué es una relación entre tablas?",
        "options": [
            "Una conexión lógica entre tablas mediante una columna común",
            "Una forma de cambiar colores",
            "Una forma de crear imágenes",
            "Una contraseña de seguridad"
        ],
        "answer": "Una conexión lógica entre tablas mediante una columna común",
        "points": 5,
        "topic": "Modelo de datos"
    },
    {
        "id": "q18",
        "bloque": "Power BI: modelo de datos",
        "question": "En un modelo simple, ¿cuál suele ser una tabla de hechos?",
        "options": ["Regiones", "Calendario", "Facturación", "Segmentos"],
        "answer": "Facturación",
        "points": 5,
        "topic": "Modelo estrella"
    },
    {
        "id": "q19",
        "bloque": "Power BI: medidas y visualización",
        "question": "En Power BI, una medida DAX sirve principalmente para:",
        "options": [
            "Calcular un indicador dinámico según los filtros del reporte",
            "Cambiar el logo del reporte",
            "Importar imágenes",
            "Eliminar columnas en Excel"
        ],
        "answer": "Calcular un indicador dinámico según los filtros del reporte",
        "points": 5,
        "topic": "DAX / Medidas"
    },
    {
        "id": "q20",
        "bloque": "Power BI: medidas y visualización",
        "question": "Si quieres mostrar la evolución mensual de ingresos, ¿qué visual sería más adecuado?",
        "options": ["Gráfico de línea", "Gráfico circular", "Tarjeta de texto largo", "Imagen decorativa"],
        "answer": "Gráfico de línea",
        "points": 5,
        "topic": "Visualización"
    },
]

# ============================================================
# LÓGICA DE EVALUACIÓN
# ============================================================

def classify(pct):
    if pct < 40:
        return "Básico", "Reforzamiento básico", "Conviene reforzar fundamentos antes de la ruta intermedia."
    if pct < 65:
        return "Intermedio inicial", "Intermedio con apoyo", "Puede entrar al curso intermedio, idealmente con apoyo o material previo."
    if pct < 85:
        return "Intermedio", "Ruta intermedia", "Buen candidato para la ruta intermedia Excel + Power BI."
    return "Intermedio alto / avanzado", "Avanzado / ayudante", "Puede participar como alumno avanzado, ayudante o recibir desafíos extra."


def topic_recommendations(wrong_topics):
    mapping = {
        "Buenas prácticas de datos": "Reforzar estructura de bases: una fila por registro, encabezados claros y sin celdas combinadas.",
        "Claves de cruce": "Reforzar el concepto de claves como ID_Cliente y Código_Región para unir tablas.",
        "Limpieza de texto": "Practicar ESPACIOS, MAYUSC y NOMPROPIO para normalizar texto.",
        "Limpieza de números": "Practicar SUSTITUIR y VALOR para convertir montos escritos como texto en números reales.",
        "Cruce de datos": "Reforzar BUSCARX y el concepto de cruce mediante una clave común.",
        "KPIs con criterios": "Practicar SUMAR.SI.CONJUNTO y CONTAR.SI.CONJUNTO con criterios de región, segmento y periodo.",
        "Power Query": "Reforzar Power Query: cambiar tipos, quitar columnas, reemplazar valores y limpiar datos.",
        "Power Query / Cruce de datos": "Practicar Combinar consultas en Power Query como alternativa más robusta a BUSCARX.",
        "Automatización de limpieza": "Reforzar procesos repetibles: guardar pasos de limpieza y actualizar.",
        "Tablas dinámicas": "Practicar tablas dinámicas: Filas, Columnas, Valores, Filtros y actualización.",
        "Segmentadores / Dashboard": "Reforzar segmentadores y construcción de dashboards simples en Excel.",
        "Flujo Power BI": "Reforzar el flujo de Power BI: obtener, transformar, modelar, medir y visualizar.",
        "Modelo de datos": "Practicar relaciones entre tablas y dirección de filtros en Power BI.",
        "Modelo estrella": "Reforzar la diferencia entre tablas de hechos y dimensiones.",
        "DAX / Medidas": "Practicar medidas básicas en DAX: SUM, COUNTROWS, DISTINCTCOUNT, CALCULATE y DIVIDE.",
        "Visualización": "Reforzar selección de visuales según la pregunta: líneas para evolución, barras/columnas para comparación."
    }

    unique = []
    for topic in wrong_topics:
        if topic not in unique:
            unique.append(topic)

    if not unique:
        return ["Excelente resultado. Puede apoyar a otros participantes o tomar desafíos avanzados."]

    return [mapping.get(topic, topic) for topic in unique]


def block_scores(detail_rows):
    df = pd.DataFrame(detail_rows)
    grouped = df.groupby("bloque", as_index=False).agg(
        puntos_obtenidos=("puntos_obtenidos", "sum"),
        puntos_totales=("puntos_totales", "sum")
    )
    grouped["% logro"] = (grouped["puntos_obtenidos"] / grouped["puntos_totales"] * 100).round(0).astype(int)
    return grouped


def save_to_supabase(summary_row, detail_rows):
    # Inserta resultado resumen y devuelve id generado.
    result = supabase.table("results").insert(summary_row).execute()
    result_id = result.data[0]["id"]

    for row in detail_rows:
        row["result_id"] = result_id

    supabase.table("details").insert(detail_rows).execute()
    return result_id


def read_supabase_table(table_name):
    res = supabase.table(table_name).select("*").execute()
    return pd.DataFrame(res.data)


# ============================================================
# APP
# ============================================================

st.title("📊 Diagnóstico Excel + Power BI Intermedio")
st.caption("Respuestas guardadas en Supabase. Participantes ven su resultado; admin ve resultados acumulados.")

menu = st.sidebar.radio(
    "Selecciona una vista",
    ["Responder diagnóstico", "Panel admin"]
)

if menu == "Responder diagnóstico":
    st.info(
        "Este diagnóstico mide preparación para los módulos intermedios: Excel, Power Query, KPIs, dashboards, modelo de datos, DAX básico y visualización."
    )

    with st.form("diagnostico"):
        st.subheader("Datos del participante")
        matricula = st.text_input("Matrícula / ID colaborador")
        nombre = st.text_input("Nombre y apellido")
        email = st.text_input("Correo")
        area = st.text_input("Área / Equipo")

        st.subheader("Autopercepción")
        frecuencia_excel = st.selectbox(
            "¿Con qué frecuencia usas Excel?",
            ["Casi nunca", "Algunas veces al mes", "Todas las semanas", "Todos los días"]
        )
        frecuencia_power_bi = st.selectbox(
            "¿Con qué frecuencia usas Power BI?",
            ["Nunca lo he usado", "Lo he visto, pero casi no lo uso", "Lo uso ocasionalmente", "Lo uso frecuentemente"]
        )
        tareas_realizadas = st.multiselect(
            "¿Qué tareas has realizado? Marca todas las que apliquen.",
            [
                "Limpiar datos en Excel",
                "Usar fórmulas como SI, BUSCARX, SUMAR.SI.CONJUNTO",
                "Crear tablas dinámicas",
                "Crear gráficos o dashboards en Excel",
                "Usar Power Query en Excel",
                "Cargar datos en Power BI",
                "Crear relaciones entre tablas en Power BI",
                "Crear medidas DAX",
                "Crear dashboards en Power BI",
                "Publicar o compartir reportes en Power BI Service"
            ]
        )
        foco_reforzar = st.selectbox(
            "¿Qué te gustaría reforzar principalmente?",
            [
                "Limpieza y orden de datos",
                "Fórmulas y KPIs",
                "Tablas dinámicas y dashboards en Excel",
                "Power Query",
                "Power BI y modelos de datos",
                "DAX y medidas",
                "Visualización y storytelling"
            ]
        )

        st.subheader("Preguntas evaluadas")
        answers = {}

        for i, q in enumerate(QUESTIONS, start=1):
            st.markdown(f"**{i}. {q['question']}**")
            answers[q["id"]] = st.radio(
                "Selecciona una alternativa",
                q["options"],
                index=None,
                key=q["id"]
            )
            st.divider()

        comentario = st.text_area(
            "Describe una tarea que haces actualmente en Excel o Power BI y que te gustaría automatizar o mejorar."
        )

        submitted = st.form_submit_button("Enviar diagnóstico")

    if submitted:
        if not matricula.strip() or not nombre.strip() or not email.strip() or not area.strip():
            st.error("Completa matrícula, nombre, correo y área antes de enviar.")
            st.stop()

        unanswered = [q for q in QUESTIONS if answers.get(q["id"]) is None]
        if unanswered:
            st.error("Faltan preguntas por responder.")
            st.stop()

        max_score = sum(q["points"] for q in QUESTIONS)
        score = 0
        wrong_topics = []
        detail_rows = []

        for q in QUESTIONS:
            user_answer = answers[q["id"]]
            correct = user_answer == q["answer"]
            earned = q["points"] if correct else 0
            score += earned

            if not correct:
                wrong_topics.append(q["topic"])

            detail_rows.append({
                "bloque": q["bloque"],
                "pregunta": q["question"],
                "respuesta_participante": user_answer,
                "respuesta_correcta": q["answer"],
                "correcta": "Sí" if correct else "No",
                "tema": q["topic"],
                "puntos_obtenidos": earned,
                "puntos_totales": q["points"]
            })

        pct = round(score / max_score * 100)
        nivel, ruta, mensaje = classify(pct)
        recomendaciones = topic_recommendations(wrong_topics)
        resumen_bloques = block_scores(detail_rows)

        summary_row = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "matricula": matricula.strip(),
            "nombre": nombre.strip(),
            "email": email.strip(),
            "area": area.strip(),
            "frecuencia_excel": frecuencia_excel,
            "frecuencia_power_bi": frecuencia_power_bi,
            "tareas_realizadas": " | ".join(tareas_realizadas),
            "foco_reforzar_autopercibido": foco_reforzar,
            "puntaje": score,
            "puntaje_maximo": max_score,
            "puntaje_pct": pct,
            "nivel_sugerido": nivel,
            "ruta_recomendada": ruta,
            "recomendaciones_refuerzo": " | ".join(recomendaciones),
            "comentario_participante": comentario
        }

        try:
            save_to_supabase(summary_row, detail_rows)
        except Exception as e:
            st.error("No se pudo guardar en Supabase. Revisa tus credenciales, tablas o políticas RLS.")
            st.exception(e)
            st.stop()

        st.success("Diagnóstico enviado y guardado correctamente.")
        st.metric("Puntaje", f"{pct}%", f"{score}/{max_score} puntos")
        st.subheader(f"Nivel sugerido: {nivel}")
        st.write(mensaje)
        st.write(f"**Ruta recomendada:** {ruta}")

        st.subheader("Temas recomendados para reforzar")
        for rec in recomendaciones:
            st.write(f"• {rec}")

        st.subheader("Resultado por bloque")
        st.dataframe(resumen_bloques, use_container_width=True)

        st.download_button(
            "Descargar mi resultado individual",
            data=pd.DataFrame([summary_row]).to_csv(index=False, encoding="utf-8-sig"),
            file_name=f"resultado_{matricula.strip()}_{nombre.strip().replace(' ', '_')}.csv",
            mime="text/csv"
        )

elif menu == "Panel admin":
    st.subheader("Panel admin")
    st.write("Solo el facilitador debería tener acceso a esta clave.")

    password = st.text_input("Clave de admin", type="password")

    if password == ADMIN_PASSWORD:
        st.success("Acceso concedido.")

        try:
            df_results = read_supabase_table("results")
            df_details = read_supabase_table("details")
        except Exception as e:
            st.error("No se pudieron leer los datos desde Supabase.")
            st.exception(e)
            st.stop()

        if df_results.empty:
            st.info("Aún no hay resultados guardados.")
        else:
            st.subheader("Resumen general")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Participantes", len(df_results))
            col2.metric("Promedio", f"{df_results['puntaje_pct'].mean():.1f}%")
            col3.metric("Mínimo", f"{df_results['puntaje_pct'].min():.0f}%")
            col4.metric("Máximo", f"{df_results['puntaje_pct'].max():.0f}%")

            st.subheader("Distribución por nivel")
            nivel_counts = df_results["nivel_sugerido"].value_counts().reset_index()
            nivel_counts.columns = ["Nivel", "Cantidad"]
            st.dataframe(nivel_counts, use_container_width=True)

            st.subheader("Resultados por persona")
            cols_to_show = [
                "created_at", "matricula", "nombre", "email", "area", "puntaje_pct",
                "nivel_sugerido", "ruta_recomendada", "recomendaciones_refuerzo",
                "foco_reforzar_autopercibido", "comentario_participante"
            ]
            cols_to_show = [c for c in cols_to_show if c in df_results.columns]
            st.dataframe(df_results[cols_to_show], use_container_width=True)

            st.download_button(
                "Descargar resultados resumen CSV",
                data=df_results.to_csv(index=False, encoding="utf-8-sig"),
                file_name="resultados_diagnostico_intermedio.csv",
                mime="text/csv"
            )

            if not df_details.empty:
                st.download_button(
                    "Descargar detalle pregunta por pregunta CSV",
                    data=df_details.to_csv(index=False, encoding="utf-8-sig"),
                    file_name="detalle_respuestas_diagnostico_intermedio.csv",
                    mime="text/csv"
                )

    elif password:
        st.error("Clave incorrecta.")
