import random
import unicodedata


def normalize(text: str) -> str:
    return unicodedata.normalize("NFKD", text)\
        .encode("ASCII", "ignore")\
        .decode("utf-8")\
        .lower()


def analyze_text(text: str) -> dict:
    t = normalize(text)

    # ---------------------------
    # Radicais humanos (toleram erro)
    # ---------------------------
    overload_words = [
        "cansad", "exaust", "esgot", "sobrecarreg",
        "pesad", "sem energia", "sem forca", "sem animo"
    ]

    sadness_words = [
        "trist", "desanim", "pra baixo", "abatid"
    ]

    irritation_words = [
        "irrit", "estress", "raiva", "nervos"
    ]

    calm_words = [
        "calma", "tranquil", "em paz", "seren"
    ]

    joy_words = [
        "feliz", "leve", "bem", "animad", "content"
    ]

    relational_words = [
        "enganad", "passaram pra tras", "passaram p tras",
        "traid", "decepcion", "desapont",
        "quebra de confianca", "confianca quebrada",
        "me senti usado", "me senti usada"
    ]

    discomfort_words = [
        "desconfort", "estranh", "clima ruim",
        "situacao estranha", "me senti mal com",
        "nao me senti bem com"
    ]

    # ---------------------------
    # Decisão principal (ordem importa)
    # ---------------------------
    if any(w in t for w in overload_words):
        emotions = ["cansaço emocional"]
        themes = ["desgaste do dia"]
        intensity = "media"

    elif any(w in t for w in sadness_words):
        emotions = ["tristeza presente"]
        themes = ["estado emocional"]
        intensity = "media-baixa"

    elif any(w in t for w in relational_words):
        emotions = ["frustração relacional"]
        themes = ["relações interpessoais"]
        intensity = "media"

    elif any(w in t for w in discomfort_words):
        emotions = ["desconforto emocional"]
        themes = ["interações sociais"]
        intensity = "media-baixa"

    elif any(w in t for w in irritation_words):
        emotions = ["tensão emocional"]
        themes = ["pressão cotidiana"]
        intensity = "media"

    elif any(w in t for w in joy_words):
        emotions = ["leveza"]
        themes = ["bem-estar"]
        intensity = "baixa"

    elif any(w in t for w in calm_words):
        emotions = ["tranquilidade"]
        themes = ["estabilidade"]
        intensity = "baixa"

    else:
        emotions = ["estado neutro"]
        themes = ["rotina"]
        intensity = "baixa"

    # ---------------------------
    # Resumos mais humanos
    # ---------------------------
    summary_templates = {
        "cansaço emocional": [
            "O texto indica um dia marcado por cansaço e pouca energia.",
            "Há sinais de desgaste que parecem ter acompanhado o dia."
        ],
        "tristeza presente": [
            "O texto expressa a presença de tristeza de forma direta.",
            "Há um tom de tristeza reconhecido no relato."
        ],
        "tensão emocional": [
            "O texto sugere um dia com certa tensão acumulada.",
            "Há indícios de incômodo emocional ao longo do dia."
        ],
        "leveza": [
            "O texto transmite uma sensação de leveza e bem-estar.",
            "Há sinais de um estado emocional mais positivo no dia."
        ],
        "tranquilidade": [
            "O relato reflete um momento de calma e estabilidade.",
            "O texto transmite uma sensação de tranquilidade."
        ],
        "estado neutro": [
            "O texto descreve um dia comum, sem grandes oscilações emocionais.",
            "O relato aponta para um dia funcional e estável."
        ],
                "frustração relacional": [
            "O texto expressa frustração ligada a uma relação ou interação com outra pessoa.",
            "Há um sentimento de desapontamento relacionado a expectativas quebradas."
        ],
        "desconforto emocional": [
            "O relato aponta para um desconforto surgido em uma situação social.",
            "Há indícios de incômodo em relação à atitude de alguém."
        ],

    }

    summary = random.choice(summary_templates[emotions[0]])

    follow_up_question = random.choice([
        "Teve algum momento específico que ficou mais marcado nesse dia?",
        "Esse sentimento apareceu por causa de algo em particular?",
        "Foi algo constante ou apareceu só em alguns momentos?"
    ])

    return {
        "emotions": emotions,
        "themes": themes,
        "intensity": intensity,
        "summary": summary,
        "follow_up_question": follow_up_question
    }
