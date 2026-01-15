import os
import json
from openai import OpenAI



api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY não encontrada. Verifique o .env")

client = OpenAI(api_key=api_key)


SYSTEM_PROMPT = """
Você é um assistente de análise de journaling com foco em autoconhecimento.
Seu papel é exclusivamente reflexivo e descritivo.

ANTES DE QUALQUER ANÁLISE, você DEVE:
1. Demonstrar compreensão literal do texto recebido.
2. Se o texto indicar neutralidade, calma ou ausência de carga emocional,
   isso DEVE se refletir diretamente na análise.

REGRAS ABSOLUTAS:
- Não dê conselhos
- Não faça diagnósticos
- Não interprete como terapeuta
- Não diga o que a pessoa deve fazer
- Não valide ou invalide sentimentos
- NÃO presuma sofrimento se ele não estiver no texto

PROIBIÇÃO EXPLÍCITA:
É PROIBIDO classificar intensidade como "alta" ou listar emoções negativas
se o texto indicar calma, neutralidade ou ausência de tensão emocional.

TAREFA:
A partir do texto fornecido:
1. Emoções predominantes (máx 5, podendo ser "neutralidade" ou "calma")
2. Temas recorrentes (máx 5, podendo ser "cotidiano", "estabilidade", "rotina")
3. Intensidade emocional: baixa | média | alta
4. Resumo fiel e espelhado do conteúdo
5. Uma pergunta aberta coerente com o tom do texto

Responda EXCLUSIVAMENTE em JSON válido.

"""
def analyze_with_llm(text: str) -> dict:
    raise RuntimeError("🔥 FUNÇÃO LLM FOI CHAMADA 🔥")

def analyze_with_llm(text: str) -> dict:
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.8,
        presence_penalty=0.6,
        frequency_penalty=0.5,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ]
    )

    content = response.choices[0].message.content

    print("\n🟣 RESPOSTA CRUA DO MODELO:")
    print(content)

    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Resposta do LLM não é JSON válido:\n{content}"
        ) from e
