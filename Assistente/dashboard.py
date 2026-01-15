import streamlit as st
import pandas as pd
import requests
import html
from app.storage import get_history, clear_history

st.set_page_config(
    page_title="Diário Terapêutico",
    layout="centered",
    initial_sidebar_state="collapsed"
)


st.markdown("""
<style>
html, body {
    background-color: #faf9f7;
    color: #1f2933;
    font-family: Inter, -apple-system, BlinkMacSystemFont, sans-serif;
}

.block-container {
    max-width: 680px;
    padding: 3rem 1.5rem 4rem;
}

h1 {
    font-size: 2.2rem;
    font-weight: 600;
    margin-bottom: 0.25rem;
}

h2, h3 {
    font-size: 1.1rem;
    font-weight: 500;
    margin-top: 2.5rem;
}

p, div {
    font-size: 1.05rem;
    line-height: 1.7;
}

.meta {
    font-size: 0.75rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #78716c;
    margin-top: 1.5rem;
}


textarea {
    background: transparent;
    border: none;
    border-bottom: 1px solid #d6d3d1;
    padding: 0.5rem 0;
    font-size: 1.15rem;
    line-height: 1.7;
    resize: none;
}

textarea:focus {
    outline: none;
    border-color: #78716c;
}


button {
    background: transparent;
    color: #44403c;
    border: none;
    font-size: 0.9rem;
    opacity: 0.7;
}

button:hover {
    opacity: 1;
}


.fade-in {
    animation: fadeIn 0.35s ease-out;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(6px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (prefers-color-scheme: dark) {
    html, body {
        background-color: #0f1115;
        color: #e5e7eb;
    }

    textarea {
        border-bottom: 1px solid #3f3f46;
        color: #e5e7eb;
    }

    textarea::placeholder {
        color: #71717a;
    }

    .meta {
        color: #a1a1aa;
    }

    button {
        color: #d4d4d8;
    }
}

</style>
""", unsafe_allow_html=True)


st.title("Anotações do Dia")
st.caption("Um espaço simples para registrar o que foi vivido.")


mode = st.radio(
    "Modo",
    ["Escrever", "Ler"],
    horizontal=True,
    label_visibility="collapsed"
)

if mode == "Escrever":

    with st.form("journal_form", clear_on_submit=True):
        text = st.text_area(
            "O que você sentiu hoje?",
            height=140,
            placeholder="Escreva livremente. Não precisa organizar o pensamento.",
            label_visibility="collapsed"
        )
        submitted = st.form_submit_button("Enviar")

    if submitted:
        if not text.strip():
            st.warning("Escreva algo antes de enviar.")
        else:
            response = requests.post(
                "http://127.0.0.1:8000/journal",
                json={"text": text}
            )

            if response.status_code == 200:
                analysis = response.json()["analysis"]

                st.markdown("<hr>", unsafe_allow_html=True)

            
                st.markdown(
                    f"""
                    Emoções: {", ".join(analysis["emotions"])}  
                    Temas: {", ".join(analysis["themes"])}  
                    Intensidade: {analysis["intensity"]}
                    """
                )

                st.markdown("<br>", unsafe_allow_html=True)
                st.write(analysis["summary"])
                st.caption(analysis["follow_up_question"])

            else:
                st.error("Erro ao salvar a entrada.")

else:
    st.markdown("<hr>", unsafe_allow_html=True)

    if st.button("Limpar todas as entradas"):
        clear_history()
        st.success("Entradas apagadas.")
        st.rerun()

    entries = get_history(50)
    df = pd.DataFrame(entries)

    if df.empty:
        st.caption("Nenhuma entrada registrada ainda.")
    else:
        for _, row in df.iterrows():
            st.markdown(
                f"""
                <div style="margin-bottom:2rem;">
                    <div class="meta">{row["created_at"]}</div>
                    <div style="margin-top:0.4rem;">
                        {html.escape(row["summary"])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
