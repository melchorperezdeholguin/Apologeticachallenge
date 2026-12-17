"""
PURGATORIO — Para Apologetas
Versión Streamlit (didáctica y profesional)

Cómo ejecutar:
    streamlit run app.py

Requisitos:
    pip install streamlit
"""

import random
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

import streamlit as st

# ============================================================
# 1. DATOS DEL JUEGO (preguntas)
# ============================================================
# Cada pregunta tiene:
#   - tema: categoría (ej. "Sola Scriptura")
#   - pregunta: la objeción del adversario
#   - opciones: lista de 4 posibles respuestas
#   - correcta: índice (0-3) de la respuesta correcta
#   - explicacion: por qué es correcta + referencias


@dataclass(frozen=True)
class Pregunta:
    tema: str
    pregunta: str
    opciones: List[str]
    correcta: int
    explicacion: str


# ---------- Preguntas contra Protestantes ----------
PREGUNTAS_PROTESTANTES: List[Pregunta] = [
    Pregunta(
        tema="Sola Scriptura",
        pregunta="La Biblia es la única autoridad. La Tradición y el Magisterio son invenciones humanas posteriores.",
        opciones=[
            "Correcto. Solo la Escritura es inspirada e infalible.",
            "La Escritura es norma suprema, pero la Tradición apostólica y el Magisterio la interpretan legítimamente (2 Tes 2,15; 1 Tim 3,15).",
            "La Tradición es igual de importante que la Biblia y puede contradecirla.",
            "El Papa puede cambiar lo que dice la Biblia cuando quiera.",
        ],
        correcta=1,
        explicacion="San Pablo manda mantener las tradiciones orales y escritas (2 Tes 2,15). La Iglesia es 'columna y fundamento de la verdad' (1 Tim 3,15). La Escritura nació dentro de la Iglesia, no al margen de ella.",
    ),
    Pregunta(
        tema="Iglesia visible",
        pregunta="Jesús no fundó una institución jerárquica. La verdadera Iglesia es invisible y solo de los creyentes.",
        opciones=[
            "Exacto. Cualquier grupo de creyentes es la Iglesia.",
            "Jesús fundó una Iglesia visible con autoridad (Mt 16,18-19; 18,17-18) y sucesión apostólica.",
            "La Iglesia solo existe en el cielo.",
            "Pedro nunca tuvo autoridad especial sobre los demás apóstoles.",
        ],
        correcta=1,
        explicacion="Mt 16,18-19 entrega a Pedro las llaves y el poder de atar y desatar. Mt 18,17 habla de 'decirlo a la Iglesia'. Hechos y las cartas pastorales muestran estructura (obispos, presbíteros, diáconos).",
    ),
    Pregunta(
        tema="María",
        pregunta="Llamar a María 'Madre de Dios' es exagerado e idolátrico. Ella solo fue madre de la naturaleza humana de Jesús.",
        opciones=[
            "Correcto. Solo se puede decir 'Madre de Jesús', no de Dios.",
            "Como Jesús es una sola Persona divina, María es verdaderamente Madre de Dios (Theotokos). Negarlo divide a Cristo.",
            "María es divina como Dios.",
            "El título Theotokos fue inventado en la Edad Media.",
        ],
        correcta=1,
        explicacion="El Concilio de Éfeso (431) definió Theotokos precisamente para defender que Jesús es una sola Persona. Si María solo es madre de 'una naturaleza', se cae en nestorianismo.",
    ),
    Pregunta(
        tema="Eucaristía",
        pregunta="La Eucaristía es solo un símbolo. Jesús hablaba metafóricamente cuando dijo 'esto es mi cuerpo'.",
        opciones=[
            "Sí, es puramente simbólico como cuando dijo 'yo soy la puerta'.",
            "En Jn 6 y en la Última Cena el lenguaje es realista. La Iglesia siempre lo entendió como presencia real, no mera metáfora.",
            "El pan se convierte en cuerpo solo espiritualmente, no realmente.",
            "Solo los sacerdotes pueden creer en la presencia real.",
        ],
        correcta=1,
        explicacion="En Jn 6 muchos discípulos se van precisamente porque el discurso es duro y realista. San Pablo habla de 'el cuerpo y la sangre del Señor' y de juicio por recibirlo indignamente (1 Cor 11).",
    ),
    Pregunta(
        tema="Sacramentos",
        pregunta="Los sacramentos son obras humanas que no salvan. Solo la fe salva.",
        opciones=[
            "Correcto. Los sacramentos son opcionales.",
            "Los sacramentos son signos eficaces instituidos por Cristo que confieren la gracia que significan. La fe y los sacramentos no se oponen.",
            "Solo el bautismo es sacramento verdadero.",
            "Los sacramentos son magia blanca católica.",
        ],
        correcta=1,
        explicacion="Jesús instituye el bautismo (Mt 28,19), la Eucaristía, el perdón de los pecados (Jn 20,23), etc. Hechos 2,38 une conversión, bautismo y perdón de pecados.",
    ),
    Pregunta(
        tema="Santos e intercesión",
        pregunta="Orar a los santos es necromancia y roba la gloria a Dios. Solo se puede orar a Dios.",
        opciones=[
            "Exacto. Pedir a los santos es idolatría.",
            "Los santos vivos en Cristo interceden (Ap 5,8; 8,3-4). Pedir su intercesión es como pedir oración a un hermano en la tierra, pero más eficaz.",
            "Los santos no saben nada de lo que pasa en la tierra.",
            "Solo María puede interceder, los demás no.",
        ],
        correcta=1,
        explicacion="La Comunión de los Santos es doctrina bíblica. Hebreos 12 habla de la 'nube de testigos'. Apocalipsis muestra a los santos ofreciendo las oraciones de los fieles.",
    ),
    Pregunta(
        tema="Purgatorio",
        pregunta="El Purgatorio no aparece en la Biblia. Es una invención medieval para vender indulgencias.",
        opciones=[
            "Correcto. No existe ninguna purificación después de la muerte.",
            "La Escritura habla de purificación (1 Cor 3,11-15; 2 Mac 12,43-46; Mt 12,32). La Iglesia desarrolló el nombre, no la realidad.",
            "El Purgatorio es un segundo infierno temporal.",
            "Solo los muy pecadores van al Purgatorio.",
        ],
        correcta=1,
        explicacion="1 Cor 3 habla de ser salvado 'como a través del fuego'. 2 Macabeos muestra oración por los muertos. Mt 12,32 implica que algunos pecados pueden perdonarse 'en el siglo venidero'.",
    ),
    Pregunta(
        tema="Justificación",
        pregunta="El hombre es justificado solo por la fe, sin las obras. Santiago se contradice con Pablo.",
        opciones=[
            "Pablo tiene razón, Santiago está equivocado.",
            "Pablo habla de obras de la Ley (ceremoniales). Santiago habla de obras de caridad que demuestran la fe viva. Ambos se complementan.",
            "Las obras reemplazan a la fe.",
            "La justificación es solo un decreto externo de Dios sin cambio interior.",
        ],
        correcta=1,
        explicacion="Pablo en Romanos y Gálatas combate la justificación por la Ley mosaica. Santiago 2 combate una fe muerta sin obras. Trento afirma justificación por la gracia mediante la fe que obra por el amor.",
    ),
    Pregunta(
        tema="Papado",
        pregunta="Pedro nunca fue Papa de Roma. El papado es una construcción política posterior.",
        opciones=[
            "No hay evidencia de que Pedro estuviera en Roma.",
            "La tradición unánime antigua (Ignacio, Ireneo, Clemente) y la arqueología confirman el ministerio de Pedro en Roma y su martirio allí.",
            "Pedro fue solo apóstol de los judíos, Pablo de los gentiles, ninguno tuvo primado.",
            "El Papa es solo un obispo más sin autoridad especial.",
        ],
        correcta=1,
        explicacion="Ireneo (c. 180) ya enumera la sucesión de los obispos de Roma desde Pedro y Pablo. Las catacumbas y la tradición litúrgica temprana son coherentes con el martirio petrino en Roma.",
    ),
    Pregunta(
        tema="Imágenes",
        pregunta="Las imágenes y estatuas están prohibidas por el Decálogo. Los católicos son idólatras.",
        opciones=[
            "Sí, cualquier imagen religiosa es idolatría.",
            "Dios prohibió las imágenes de ídolos. Él mismo mandó imágenes en el Templo (querubines, serpiente de bronce). La veneración no es adoración (latría).",
            "Solo se pueden tener crucifijos, no imágenes de santos.",
            "Las imágenes tienen poder mágico por sí mismas.",
        ],
        correcta=1,
        explicacion="Éxodo 25 y Números 21 muestran a Dios mandando imágenes. El II Concilio de Nicea (787) distinguió claramente adoración (solo a Dios) de veneración (a las imágenes como memoriales).",
    ),
    Pregunta(
        tema="Bautismo de niños",
        pregunta="El bautismo es solo para adultos que confiesan su fe. Bautizar bebés no tiene sentido.",
        opciones=[
            "Correcto. El bautismo requiere fe personal consciente.",
            "La circuncisión se hacía a los ocho días. Col 2,11-12 une circuncisión y bautismo. Hechos habla de 'casas' enteras bautizadas. La gracia no depende de la edad.",
            "Los niños no tienen pecado original, por eso no necesitan bautismo.",
            "El bautismo de niños es válido solo si después confirman la fe a los 18 años.",
        ],
        correcta=1,
        explicacion="La práctica de bautizar niños es antiquísima (Orígenes, Hipólito, Cipriano). La teología del pecado original y de la gracia sacramental la sostiene.",
    ),
    Pregunta(
        tema="Confesión",
        pregunta="Solo Dios puede perdonar pecados. Confesarse con un sacerdote es innecesario y antibíblico.",
        opciones=[
            "Exacto. Jn 20,23 se refiere solo a predicar el Evangelio.",
            "Jesús dio a los apóstoles el poder de perdonar y retener pecados (Jn 20,21-23). La Iglesia ejerce ese ministerio desde el principio.",
            "Solo se pueden confesar pecados graves, los veniales no.",
            "El sacerdote perdona por su propia autoridad, no por la de Cristo.",
        ],
        correcta=1,
        explicacion="Jn 20 es claro: 'A quienes perdonéis los pecados, les quedan perdonados'. Santiago 5,16 manda confesar los pecados unos a otros.",
    ),
]


# ---------- Preguntas contra Ateos ----------
PREGUNTAS_ATEOS: List[Pregunta] = [
    Pregunta(
        tema="Existencia de Dios",
        pregunta="No hay ninguna evidencia de que Dios exista. Es solo una creencia sin pruebas.",
        opciones=[
            "Correcto. La fe es ciega por definición.",
            "Hay argumentos filosóficos sólidos (cosmológico, teleológico, moral, de la contingencia) y evidencias históricas sobre Jesús. La fe no es irracional.",
            "Dios se puede demostrar en un laboratorio.",
            "Solo se puede creer por sentimiento, nunca por razón.",
        ],
        correcta=1,
        explicacion="Santo Tomás, Leibniz, el ajuste fino del universo, la existencia de verdades morales objetivas y el argumento de la contingencia son caminos racionales. La fe católica es 'fides quaerens intellectum'.",
    ),
    Pregunta(
        tema="Problema del mal",
        pregunta="Si Dios es bueno y todopoderoso, no debería existir el mal y el sufrimiento. Por tanto Dios no existe.",
        opciones=[
            "El mal demuestra que Dios no puede existir o no es bueno.",
            "El mal es consecuencia del libre albedrío y de un mundo en proceso. Dios puede sacar bien del mal (Rm 8,28) y el sufrimiento de Cristo le da sentido redentor.",
            "Dios creó el mal deliberadamente para divertirse.",
            "El mal es solo una ilusión.",
        ],
        correcta=1,
        explicacion="El argumento lógico del mal no demuestra la inexistencia de Dios; como máximo plantea un misterio. La respuesta cristiana no es solo filosófica: es la Cruz.",
    ),
    Pregunta(
        tema="Ciencia y fe",
        pregunta="La ciencia ha demostrado que Dios no es necesario. La evolución y el Big Bang eliminan al Creador.",
        opciones=[
            "Sí, la ciencia ha reemplazado a Dios.",
            "La ciencia explica el 'cómo' de los procesos naturales. Dios responde al 'por qué' hay un universo ordenado e inteligible. Muchos científicos creyentes no ven contradicción.",
            "El Big Bang fue inventado por sacerdotes católicos para engañar.",
            "La evolución demuestra que el hombre no tiene alma.",
        ],
        correcta=1,
        explicacion="El Big Bang fue propuesto por el sacerdote Georges Lemaître. La Iglesia no tiene problema con la evolución teísta. La ciencia presupone un universo racional; eso es compatible con un Logos creador.",
    ),
    Pregunta(
        tema="Moral sin Dios",
        pregunta="Se puede ser perfectamente moral sin creer en Dios. La ética no necesita religión.",
        opciones=[
            "Sí, la moral es solo consenso social o evolución biológica.",
            "Se puede actuar moralmente sin creer, pero el fundamento objetivo del bien y del mal, y la dignidad absoluta de la persona, se sostienen mejor desde Dios.",
            "Sin Dios todo está permitido y la gente se vuelve automáticamente inmoral.",
            "La moral católica es solo miedo al castigo.",
        ],
        correcta=1,
        explicacion="El argumento no es que los ateos sean inmorales. Es que si el hombre es solo materia, la dignidad inviolable y los deberes absolutos se vuelven difíciles de fundamentar más allá de preferencias o utilidad.",
    ),
    Pregunta(
        tema="Jesús histórico",
        pregunta="Jesús probablemente no existió, o fue solo un predicador apocalíptico cuyas historias se exageraron.",
        opciones=[
            "No hay evidencia histórica seria de Jesús.",
            "La existencia de Jesús es una de las mejor atestiguadas de la antigüedad (Tácito, Josefo, cartas de Pablo, Evangelios). El debate serio es sobre su identidad, no su existencia.",
            "Jesús fue un mito solar inventado en el siglo IV.",
            "Solo los Evangelios hablan de Jesús, y son propaganda.",
        ],
        correcta=1,
        explicacion="Prácticamente ningún historiador serio niega la existencia de Jesús de Nazaret. Las fuentes cristianas y no cristianas del siglo I-II son suficientes según los criterios históricos ordinarios.",
    ),
    Pregunta(
        tema="Resurrección",
        pregunta="La resurrección de Jesús es un mito. Los discípulos inventaron la historia o tuvieron alucinaciones.",
        opciones=[
            "Es el escenario más probable: mito o alucinación colectiva.",
            "El sepulcro vacío, las apariciones múltiples a individuos y grupos, la transformación de los discípulos y el surgimiento temprano de la fe en la resurrección son hechos difíciles de explicar sin un evento real.",
            "Jesús no murió realmente en la cruz (teoría del desmayo).",
            "Los Evangelios se escribieron siglos después, por eso inventaron la resurrección.",
        ],
        correcta=1,
        explicacion="Las teorías alternativas (robo del cuerpo, alucinaciones, leyenda tardía) tienen serios problemas históricos. El kerigma de 1 Cor 15 es muy temprano. Algo extraordinario ocurrió.",
    ),
    Pregunta(
        tema="Biblia",
        pregunta="La Biblia está llena de contradicciones, errores científicos e históricos. No puede ser palabra de Dios.",
        opciones=[
            "Sí, es un libro humano con errores evidentes.",
            "La Biblia tiene géneros literarios diversos. No es un tratado científico. Las aparentes contradicciones muchas veces se resuelven con contexto, género y crítica textual seria.",
            "Cada palabra de la Biblia debe tomarse de forma literal y científica.",
            "La Iglesia inventó los libros de la Biblia en el Concilio de Nicea.",
        ],
        correcta=1,
        explicacion="La inspiración no implica dictado mecánico ni que Dios corrija el conocimiento cosmológico de la época. El sentido literal y los géneros son claves de interpretación.",
    ),
    Pregunta(
        tema="Infierno",
        pregunta="Un Dios de amor no puede condenar a nadie al infierno eterno. Eso es cruel e incompatible con la bondad divina.",
        opciones=[
            "El infierno demuestra que el Dios cristiano es un tirano.",
            "El infierno es la consecuencia definitiva del rechazo libre y obstinado de Dios. Dios respeta la libertad humana hasta el final.",
            "Todo el mundo se salva automáticamente al final (apocatástasis).",
            "El infierno es solo temporal, como el Purgatorio.",
        ],
        correcta=1,
        explicacion="El infierno no es un 'castigo arbitrario' de un Dios vengativo, sino la autoexclusión definitiva de la comunión con Dios. La libertad real implica la posibilidad real de rechazar el amor.",
    ),
    Pregunta(
        tema="Milagros",
        pregunta="Los milagros violan las leyes de la naturaleza. Por tanto no pueden ocurrir. Son leyendas o fraudes.",
        opciones=[
            "Las leyes de la naturaleza son absolutas e inviolables.",
            "Las leyes de la naturaleza describen el curso regular. Un milagro es una intervención excepcional de la Causa Primera, no una 'violación' absurda.",
            "Los milagros solo ocurrían en la antigüedad, hoy ya no.",
            "Todos los milagros reportados han sido desmentidos científicamente.",
        ],
        correcta=1,
        explicacion="Hume asumía que un milagro es tan improbable que ninguna evidencia basta. Pero si Dios existe, un milagro no es intrínsecamente imposible. La cuestión se vuelve histórica y de evidencia concreta.",
    ),
    Pregunta(
        tema="Religión y violencia",
        pregunta="La religión ha sido la principal causa de guerras y sufrimiento en la historia. El mundo sería mejor sin ella.",
        opciones=[
            "Sí, eliminando la religión se eliminaría la mayor parte de la violencia.",
            "La religión ha sido usada para justificar violencia, pero las mayores matanzas del siglo XX fueron ideologías ateas o seculares. El problema es el corazón humano, no solo la religión.",
            "Todas las guerras de la historia fueron religiosas.",
            "El cristianismo es la religión más violenta de todas.",
        ],
        correcta=1,
        explicacion="Las guerras de religión existen, y son un escándalo. Pero atribuir 'la mayor parte' de la violencia humana a la religión es históricamente falso. El siglo XX ofrece un contraejemplo masivo.",
    ),
    Pregunta(
        tema="Sentido de la vida",
        pregunta="El universo es producto del azar. La vida no tiene sentido objetivo. Cada uno inventa el suyo.",
        opciones=[
            "Correcto. El sentido es puramente subjetivo.",
            "Si el universo y la conciencia son solo azar + necesidad física, el sentido objetivo se vuelve muy problemático. La fe cristiana afirma un sentido real fundado en el Amor creador.",
            "El sentido de la vida es solo sobrevivir y reproducirse.",
            "Preguntarse por el sentido ya es una ilusión evolutiva inútil.",
        ],
        correcta=1,
        explicacion="El anhelo de sentido, verdad, belleza y justicia parece excesivo para un universo puramente material. La propuesta cristiana no elimina el misterio, pero lo orienta hacia una Persona.",
    ),
    Pregunta(
        tema="Fe y razón",
        pregunta="La fe es creer sin evidencia. Es lo opuesto a la razón y a la ciencia.",
        opciones=[
            "Exacto. Fe = superstición.",
            "La fe cristiana es confianza razonada en una revelación. No es 'creer sin pruebas', sino adherirse a lo que la razón puede mostrar como creíble y que la supera.",
            "La razón debe someterse ciegamente a la fe sin preguntar nada.",
            "Ciencia y fe son siempre enemigas irreconciliables.",
        ],
        correcta=1,
        explicacion="San Agustín y Santo Tomás insistieron en que la fe busca entender. El Credo no es un salto en la oscuridad absoluta, sino una respuesta a signos (creación, historia de Israel, Cristo, Iglesia).",
    ),
]


# ============================================================
# 2. CONFIGURACIÓN Y CONSTANTES
# ============================================================

MAX_LIVES = 3
QUESTIONS_PER_RUN = 12  # Cuántas preguntas se eligen al azar por partida

# Rangos de "porcentaje de hereje"
def obtener_rango(porcentaje_hereje: int) -> Tuple[str, str]:
    """Devuelve (nombre del rango, mensaje motivacional)."""
    if porcentaje_hereje <= 10:
        return "DEFENSOR DE LA FE", "Puedes debatir con cualquiera. Eres un defensor de la fe."
    if porcentaje_hereje <= 25:
        return "APOLOGETA SÓLIDO", "Sólido. Sigue estudiando y serás formidable."
    if porcentaje_hereje <= 40:
        return "APRENDIZ DE APOLOGETA", "Vas por buen camino. Te falta poco para salir del Purgatorio."
    if porcentaje_hereje <= 60:
        return "EN EL PURGATORIO", "Necesitas purificarte y estudiar más. Vuelve a las fuentes."
    if porcentaje_hereje <= 80:
        return "TIBIO, EN PELIGRO", "Estás en peligro. No te quedes en la tibieza."
    return "HEREJE", "Te quedaste en la primera terraza. Empieza de nuevo con más atención."


# ============================================================
# 3. ESTADO DE LA PARTIDA (session_state)
# ============================================================
# Streamlit guarda el estado entre recargas en st.session_state.
# Aquí inicializamos todo lo que necesitamos para el juego.


def inicializar_estado():
    """Crea las variables de sesión si aún no existen."""
    defaults = {
        "pantalla": "inicio",          # inicio | personaje | modo | pregunta | feedback | resultados | revision
        "personaje": None,             # "Teólogo" | "Templario"
        "modo": None,                  # "Protestantes" | "Ateos"
        "preguntas": [],               # lista de Pregunta de esta partida
        "indice": 0,                   # pregunta actual
        "correctas": 0,
        "vidas": MAX_LIVES,
        "racha": 0,
        "racha_maxima": 0,
        "errores": [],                 # lista de (Pregunta, indice_elegido)
        "respondidas": 0,
        "ultima_correcta": None,       # True/False de la última respuesta
        "ultima_elegida": None,        # índice elegido
    }
    for clave, valor in defaults.items():
        if clave not in st.session_state:
            st.session_state[clave] = valor


def reiniciar_partida():
    """Vuelve al inicio limpiando el progreso de la partida actual."""
    st.session_state.pantalla = "inicio"
    st.session_state.personaje = None
    st.session_state.modo = None
    st.session_state.preguntas = []
    st.session_state.indice = 0
    st.session_state.correctas = 0
    st.session_state.vidas = MAX_LIVES
    st.session_state.racha = 0
    st.session_state.racha_maxima = 0
    st.session_state.errores = []
    st.session_state.respondidas = 0
    st.session_state.ultima_correcta = None
    st.session_state.ultima_elegida = None


def empezar_partida(modo: str):
    """Prepara las preguntas y arranca el modo elegido."""
    pool = PREGUNTAS_PROTESTANTES if modo == "Protestantes" else PREGUNTAS_ATEOS
    seleccion = list(pool)
    random.shuffle(seleccion)
    st.session_state.preguntas = seleccion[: min(QUESTIONS_PER_RUN, len(seleccion))]
    st.session_state.modo = modo
    st.session_state.indice = 0
    st.session_state.correctas = 0
    st.session_state.vidas = MAX_LIVES
    st.session_state.racha = 0
    st.session_state.racha_maxima = 0
    st.session_state.errores = []
    st.session_state.respondidas = 0
    st.session_state.pantalla = "pregunta"


# ============================================================
# 4. PANTALLAS (funciones que dibujan cada etapa)
# ============================================================

def pantalla_inicio():
    """Portada del juego."""
    st.markdown("# 🔥 PURGATORIO")
    st.markdown("### Para Apologetas")
    st.markdown("---")
    st.markdown(
        """
        Vas a subir las **terrazas del Purgatorio**.  
        En cada una te lanzan una **objeción**.

        - Si respondes bien → subes  
        - Si fallas → aprendes la explicación y sigues (mientras te queden vidas)

        > *Virgilio es la razón. Beatriz es la fe. Dante eres tú.*
        """
    )
    st.markdown("")
    if st.button("▶  EMPEZAR", type="primary", use_container_width=True):
        st.session_state.pantalla = "personaje"
        st.rerun()


def pantalla_personaje():
    """Elección de personaje."""
    st.markdown("## ¿Quién eres?")
    st.caption("Elige tu luchador")
    st.markdown("")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📖 El Teólogo")
        st.markdown("**Arma:** razón y Escritura")
        st.markdown("Argumentas con precisión, citas y lógica.")
        if st.button("Elegir Teólogo", key="btn_teologo", use_container_width=True):
            st.session_state.personaje = "Teólogo"
            st.session_state.pantalla = "modo"
            st.rerun()

    with col2:
        st.markdown("### ⚔️ El Templario")
        st.markdown("**Arma:** espada y fe")
        st.markdown("Defiendes con valor y sin miedo.")
        if st.button("Elegir Templario", key="btn_templario", use_container_width=True):
            st.session_state.personaje = "Templario"
            st.session_state.pantalla = "modo"
            st.rerun()

    st.markdown("---")
    if st.button("← Volver al inicio"):
        reiniciar_partida()
        st.rerun()


def pantalla_modo():
    """Elección de adversario."""
    st.markdown(f"## Eres **{st.session_state.personaje}**")
    st.markdown("### ¿Contra quién quieres luchar?")
    st.markdown("")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### ✝️ Contra Protestantes")
        st.markdown(
            "Iglesia · Biblia · Tradición · María  \n"
            "Sacramentos · Papado · Santos · Purgatorio"
        )
        if st.button("Combatir Protestantes", type="primary", key="btn_prot", use_container_width=True):
            empezar_partida("Protestantes")
            st.rerun()

    with col2:
        st.markdown("#### 🔬 Contra Ateos")
        st.markdown(
            "Existencia de Dios · Mal · Ciencia · Moral  \n"
            "Jesús · Resurrección · Biblia · Sentido"
        )
        if st.button("Combatir Ateos", type="primary", key="btn_ateo", use_container_width=True):
            empezar_partida("Ateos")
            st.rerun()

    st.markdown("---")
    if st.button("← Cambiar personaje"):
        st.session_state.pantalla = "personaje"
        st.rerun()


def pantalla_pregunta():
    """Muestra la pregunta actual y las 4 opciones."""
    preguntas = st.session_state.preguntas
    indice = st.session_state.indice

    # ¿Se acabó la partida?
    if indice >= len(preguntas) or st.session_state.vidas <= 0:
        st.session_state.pantalla = "resultados"
        st.rerun()
        return

    q: Pregunta = preguntas[indice]
    total = len(preguntas)

    # --- Cabecera de estado ---
    st.caption(f"**{st.session_state.modo}**  ·  {q.tema}  ·  Pregunta {indice + 1} de {total}")
    st.progress((indice) / total)

    # Vidas + racha + aciertos
    corazones = "♥" * st.session_state.vidas + "♡" * (MAX_LIVES - st.session_state.vidas)
    st.markdown(
        f"**{st.session_state.personaje}** &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"Vidas: {corazones} &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"Racha: {st.session_state.racha} &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"Aciertos: {st.session_state.correctas}"
    )
    st.markdown("---")

    # --- Objeción ---
    adversario = "Protestante" if st.session_state.modo == "Protestantes" else "Ateo"
    st.markdown(f"**{adversario} dice:**")
    st.info(q.pregunta)

    st.markdown("#### ¿Qué respondes?")

    # --- Opciones (botones) ---
    letras = ["A", "B", "C", "D"]
    for i, opcion in enumerate(q.opciones):
        if st.button(f"**{letras[i]})**  {opcion}", key=f"opt_{indice}_{i}", use_container_width=True):
            # Procesar respuesta
            st.session_state.respondidas += 1
            es_correcta = (i == q.correcta)
            st.session_state.ultima_correcta = es_correcta
            st.session_state.ultima_elegida = i

            if es_correcta:
                st.session_state.correctas += 1
                st.session_state.racha += 1
                st.session_state.racha_maxima = max(
                    st.session_state.racha_maxima, st.session_state.racha
                )
            else:
                st.session_state.vidas -= 1
                st.session_state.racha = 0
                st.session_state.errores.append((q, i))

            st.session_state.pantalla = "feedback"
            st.rerun()


def pantalla_feedback():
    """Muestra si acertaste o fallaste + la explicación."""
    preguntas = st.session_state.preguntas
    indice = st.session_state.indice
    q: Pregunta = preguntas[indice]
    es_correcta = st.session_state.ultima_correcta
    elegida = st.session_state.ultima_elegida

    if es_correcta:
        st.success("✓  CORRECTO")
        if st.session_state.racha >= 3:
            st.markdown(f"**¡Racha x{st.session_state.racha}!**")
        if st.session_state.personaje == "Teólogo":
            intro = "Bien razonado, Teólogo."
        else:
            intro = "Tu espada dio en el blanco, Templario."
        st.markdown(f"{intro}")
    else:
        st.error("✗  FALLASTE")
        corazones = "♥" * st.session_state.vidas + "♡" * (MAX_LIVES - st.session_state.vidas)
        st.markdown(f"Vidas restantes: **{corazones}**")
        st.markdown(f"**La respuesta correcta era:**  \n{q.opciones[q.correcta]}")

    st.markdown("---")
    st.markdown("#### Explicación")
    st.markdown(q.explicacion)

    st.caption("Beatriz: No te quedes ahí. Purifícate, aprende y sigue subiendo.")

    # Botón siguiente
    quedan_preguntas = (indice + 1) < len(preguntas)
    quedan_vidas = st.session_state.vidas > 0

    if quedan_preguntas and quedan_vidas:
        texto_boton = "SIGUIENTE  →"
    else:
        texto_boton = "VER RESULTADOS  →"

    if st.button(texto_boton, type="primary", use_container_width=True):
        st.session_state.indice += 1
        st.session_state.pantalla = "pregunta"
        st.rerun()


def pantalla_resultados():
    """Pantalla final con porcentaje de hereje y rango."""
    total = st.session_state.respondidas
    correctas = st.session_state.correctas

    if total == 0:
        porcentaje_hereje = 100
    else:
        porcentaje_hereje = max(0, 100 - int(correctas * 100 / total))

    rango, mensaje = obtener_rango(porcentaje_hereje)

    st.markdown("# Fin del Purgatorio")
    st.markdown(
        f"**Modo:** {st.session_state.modo}  ·  **Personaje:** {st.session_state.personaje}"
    )
    st.markdown("---")

    st.metric("Respuestas correctas", f"{correctas} de {total}")
    st.metric("Porcentaje de hereje", f"{porcentaje_hereje}%")

    # Color del rango según gravedad
    if porcentaje_hereje <= 40:
        st.success(f"### {rango}")
    elif porcentaje_hereje <= 70:
        st.warning(f"### {rango}")
    else:
        st.error(f"### {rango}")

    st.markdown(mensaje)
    st.markdown("")
    st.markdown(
        f"**Mejor racha:** {st.session_state.racha_maxima}  ·  "
        f"**Vidas restantes:** {st.session_state.vidas}  ·  "
        f"**Errores:** {len(st.session_state.errores)}"
    )

    st.markdown("---")

    # Botones finales
    col1, col2 = st.columns(2)
    with col1:
        if st.session_state.errores:
            if st.button("Revisar mis errores", use_container_width=True):
                st.session_state.pantalla = "revision"
                st.rerun()
    with col2:
        if st.button("🔄  Jugar de nuevo", type="primary", use_container_width=True):
            reiniciar_partida()
            st.session_state.pantalla = "personaje"
            st.rerun()


def pantalla_revision():
    """Muestra uno a uno los errores cometidos para aprender."""
    st.markdown("## Revisión de errores")
    st.caption("Aprende de cada fallo")
    st.markdown("---")

    if not st.session_state.errores:
        st.info("¡No tuviste errores! Excelente.")
    else:
        for i, (q, elegida) in enumerate(st.session_state.errores, 1):
            with st.expander(f"{i}. {q.tema}", expanded=(i == 1)):
                st.markdown(f"**Objeción:** {q.pregunta}")
                st.markdown(f"❌ **Tu respuesta:** {q.opciones[elegida]}")
                st.markdown(f"✅ **Correcta:** {q.opciones[q.correcta]}")
                st.markdown(f"**Explicación:** {q.explicacion}")

    st.markdown("---")
    if st.button("← Volver a resultados", use_container_width=True):
        st.session_state.pantalla = "resultados"
        st.rerun()


# ============================================================
# 5. PUNTO DE ENTRADA (router de pantallas)
# ============================================================

def main():
    # Configuración de la página
    st.set_page_config(
        page_title="Purgatorio — Para Apologetas",
        page_icon="🔥",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    # Estilos ligeros para que se vea más limpio
    st.markdown(
        """
        <style>
        .stButton > button {
            text-align: left;
        }
        div[data-testid="stMetricValue"] {
            font-size: 1.8rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    inicializar_estado()

    # Sidebar didáctica (siempre visible)
    with st.sidebar:
        st.markdown("### Guía rápida")
        st.markdown(
            """
            1. Elige personaje  
            2. Elige adversario  
            3. Responde las objeciones  
            4. Lee las explicaciones  
            5. Revisa tus errores al final
            """
        )
        st.markdown("---")
        st.markdown("**Vidas:** 3 corazones")
        st.markdown("**Racha:** aciertos seguidos")
        st.markdown("---")
        st.caption("Virgilio = razón · Beatriz = fe")

        if st.session_state.pantalla not in ("inicio",):
            if st.button("🏠 Reiniciar juego"):
                reiniciar_partida()
                st.rerun()

    # Router: muestra la pantalla según el estado
    pantalla = st.session_state.pantalla

    if pantalla == "inicio":
        pantalla_inicio()
    elif pantalla == "personaje":
        pantalla_personaje()
    elif pantalla == "modo":
        pantalla_modo()
    elif pantalla == "pregunta":
        pantalla_pregunta()
    elif pantalla == "feedback":
        pantalla_feedback()
    elif pantalla == "resultados":
        pantalla_resultados()
    elif pantalla == "revision":
        pantalla_revision()
    else:
        # Seguridad: si hay un estado raro, volvemos al inicio
        reiniciar_partida()
        st.rerun()


if __name__ == "__main__":
    main()
