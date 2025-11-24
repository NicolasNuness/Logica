import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Agente de Lógica Proposicional", page_icon="🧠")

st.title("🧠 Agente de Tradução Lógica (NL ↔ CPC)")
st.markdown("Traduza Português para Lógica Proposicional e vice-versa.")

api_key = st.sidebar.text_input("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", type="password")

def get_llm_response(prompt):
    if not api_key:
        return "⚠️ Por favor, insira uma chave de API válida."
    
    client = OpenAI(api_key=api_key)
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini", 
            messages=[
                {"role": "system", "content": "Você é um especialista em Lógica Proposicional Clássica. Use estritamente os símbolos: ¬ (não), ∧ (e), ∨ (ou), → (implica), ↔ (se e somente se)."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Erro: {str(e)}"

tab1, tab2 = st.tabs(["🔤 NL → CPC (Texto para Lógica)", "➗ CPC → NL (Lógica para Texto)"])

with tab1:
    st.subheader("Linguagem Natural para Fórmula")
    text_input = st.text_area("Digite a frase (ex: Se chover, então me molho):")
    
    if st.button("Traduzir para Fórmula"):
        if text_input:
            prompt = f"""
            Tarefa: Converter a frase em português para Lógica Proposicional.
            Frase: "{text_input}"
            
            Saída esperada:
            1. Identifique as proposições atômicas (P, Q, R, etc).
            2. Escreva a fórmula final usando símbolos LaTeX.
            
            Formato de resposta:
            Proposições:
            P = ...
            Q = ...
            Fórmula: $$...$$
            """
            resultado = get_llm_response(prompt)
            st.markdown(resultado)
        else:
            st.warning("Digite uma frase primeiro.")

with tab2:
    st.subheader("Fórmula para Linguagem Natural")
    col1, col2 = st.columns(2)
    with col1:
        formula_input = st.text_input("Fórmula (ex: P -> Q)", value="P → Q")
    with col2:
        contexto = st.text_input("Contexto (Opcional)", placeholder="Ex: Clima, Economia...")

    st.markdown("### Defina as Proposições (Opcional)")
    p_def = st.text_input("P =", placeholder="chover")
    q_def = st.text_input("Q =", placeholder="chão molhado")
    
    if st.button("Traduzir para Português"):
        definicoes = []
        if p_def: definicoes.append(f"P = {p_def}")
        if q_def: definicoes.append(f"Q = {q_def}")
        defs_str = ", ".join(definicoes) if definicoes else "Invente significados coerentes para P e Q baseados no contexto."

        prompt = f"""
        Tarefa: Converter a fórmula lógica para uma frase em português fluente.
        Fórmula: {formula_input}
        Definições: {defs_str}
        Contexto: {contexto if contexto else "Geral"}
        
        Apenas escreva a frase final traduzida.
        """
        resultado = get_llm_response(prompt)
        st.success(resultado)