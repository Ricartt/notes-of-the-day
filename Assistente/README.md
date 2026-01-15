# Anotações Diárias

Um espaço simples para registrar o que foi vivido — sem conselhos, sem julgamentos, sem dramatização.

Este projeto nasceu da ideia de que escrever já é, por si só, um ato de organização interna.  
A análise existe apenas para **espelhar**, não para explicar, corrigir ou orientar.

---

## - O que é

A **Anotações Diárias** é uma aplicação local de journaling reflexivo.

O usuário escreve livremente sobre o dia, sentimentos ou situações vividas.  
A aplicação devolve uma análise **descritiva e não diretiva**, destacando:

- Emoções percebidas  
- Temas presentes  
- Intensidade emocional aproximada  
- Um breve espelhamento textual  
- Uma pergunta aberta para reflexão futura  

Nada é armazenado na nuvem.  
Nada é compartilhado.  
Nada é interpretado como diagnóstico.

---

## - Princípios do projeto

- Não oferecer conselhos  
- Não interpretar como terapeuta  
- Não validar nem invalidar sentimentos  
- Não dramatizar emoções comuns  
- Respeitar nuances e ambivalências  
- Priorizar linguagem humana e direta  

A aplicação não tenta “entender” o usuário.  
Ela apenas **reflete o que foi escrito**.

---

## - Tecnologias utilizadas

- **Python**
- **FastAPI** — API local
- **Streamlit** — interface web
- **SQLite** — armazenamento local
- **CSS customizado** — interface 
- **Análise textual baseada em regras semânticas** (não generativa)

---

## Iniciar API
uvicorn app.main:app --reload

## Iniciar Interface
streamlit run dashboard.py
