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
  
... 
