import streamlit as st


# ============================================================
# 1. FUNÇÃO DE CORREÇÃO SIMULADA
# Esta função representa a "lógica" do sistema.
# Hoje ela retorna dados fixos, mas futuramente será aqui que
# vamos chamar o agente criado no Microsoft Foundry.
# ============================================================
def corrigir_redacao(tema, redacao):
    resultado = {
        "nota_final": 840,
        "status": "Boa redação",
        "competencias": {
            "Competência 1 - Escrita formal": 160,
            "Competência 2 - Tema e repertório": 180,
            "Competência 3 - Argumentação": 160,
            "Competência 4 - Coesão textual": 180,
            "Competência 5 - Intervenção": 160
        },
        "analise_geral": """
        A redação apresenta boa compreensão do tema e segue a estrutura
        dissertativo-argumentativa esperada no ENEM. A argumentação está
        organizada, porém poderia aprofundar melhor o repertório sociocultural
        e desenvolver com mais clareza a relação entre os argumentos.
        """,
        "pontos_fortes": [
            "Boa organização textual.",
            "Tema compreendido corretamente.",
            "Estrutura com introdução, desenvolvimento e conclusão.",
            "Presença de proposta de intervenção."
        ],
        "pontos_melhorar": [
            "Aprofundar o repertório sociocultural.",
            "Melhorar a ligação entre os argumentos.",
            "Detalhar melhor agente, ação, meio, finalidade e efeito na intervenção.",
            "Evitar períodos muito longos ou pouco claros."
        ]
    }

    return resultado


# ============================================================
# 2. CONFIGURAÇÃO INICIAL DA PÁGINA
# Aqui definimos o título da aba do navegador, o ícone e o layout.
# Essa configuração precisa ficar antes de qualquer elemento visual.
# ============================================================
st.set_page_config(
    page_title="Mentor ENEM IA",
    page_icon="📝",
    layout="wide"
)


# ============================================================
# 3. CABEÇALHO DO APLICATIVO
# Esta parte apresenta o nome do projeto e explica o objetivo.
# Usamos markdown com HTML apenas para centralizar e melhorar o visual.
# ============================================================
st.markdown(
    "<h1 style='text-align:center; margin-bottom:0;'>📝 Mentor ENEM IA</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; font-size:18px; margin-top:0;'>"
    "Seu mentor inteligente para correção de redações do ENEM"
    "</p>",
    unsafe_allow_html=True
)

st.info(
    "Avaliação automática baseada nas cinco competências oficiais do ENEM. "
    "As correções são geradas por IA e possuem caráter educacional."
)


# ============================================================
# 4. CRITÉRIOS DE AVALIAÇÃO
# Esta seção fica recolhida para diminuir a rolagem da tela.
# O usuário pode abrir quando quiser entender os critérios.
# ============================================================
with st.expander("📌 Ver critérios de avaliação do ENEM"):
    st.write(
        """
        A redação será avaliada considerando as cinco competências oficiais do ENEM:

        - **Competência 1:** domínio da modalidade escrita formal da língua portuguesa.
        - **Competência 2:** compreensão da proposta de redação e aplicação de repertório sociocultural.
        - **Competência 3:** seleção, organização e interpretação de informações, fatos e argumentos.
        - **Competência 4:** uso dos mecanismos linguísticos necessários para a construção da argumentação.
        - **Competência 5:** elaboração de proposta de intervenção para o problema abordado.
        """
    )

st.divider()


# ============================================================
# 5. ENTRADA DE DADOS DO USUÁRIO
# Aqui o usuário informa o tema e cola a redação.
# Futuramente esses dados serão enviados para o agente no Foundry.
# ============================================================
st.subheader("✍️ Envie sua redação")

tema = st.text_input(
    "Tema da redação",
    placeholder="Ex: Desafios para combater a desinformação no Brasil"
)

redacao = st.text_area(
    "Cole aqui a redação do aluno",
    height=260,
    placeholder="Digite ou cole a redação completa aqui..."
)


# ============================================================
# 6. BOTÃO DE CORREÇÃO
# Quando o usuário clicar, o sistema valida se os campos foram preenchidos.
# Se estiver tudo certo, chama a função corrigir_redacao().
# ============================================================
if st.button("Corrigir redação", type="primary"):

    if not tema.strip() or not redacao.strip():
        st.warning("Preencha o tema e a redação antes de corrigir.")

    else:
        with st.spinner("Corrigindo redação..."):
            resultado = corrigir_redacao(tema, redacao)

        st.success("Redação corrigida com sucesso!")

        # ====================================================
        # 7. RESULTADO GERAL
        # Nesta área mostramos a nota final e um resumo da avaliação.
        # Depois, essa nota virá da resposta real do agente Foundry.
        # ====================================================
        st.subheader("📊 Resultado da correção")

        nota_final = resultado["nota_final"]
        status_redacao = resultado["status"]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Nota final", nota_final)

        with col2:
            st.metric("Total possível", "1000")

        with col3:
            st.metric("Status", status_redacao)

        # ====================================================
        # 8. NOTAS POR COMPETÊNCIA DO ENEM
        # Cada competência vale de 0 a 200 pontos.
        # Usamos colunas para diminuir a rolagem e deixar visual.
        # ====================================================
        st.subheader("✅ Competências")

        competencias = resultado["competencias"]

        col_a, col_b = st.columns(2)

        for indice, (competencia, nota) in enumerate(competencias.items()):
            coluna = col_a if indice % 2 == 0 else col_b

            with coluna:
                st.write(f"**{competencia}:** {nota}/200")
                st.progress(nota / 200)

        st.divider()

        # ====================================================
        # 9. ANÁLISE TEXTUAL DA REDAÇÃO
        # Aqui mostramos uma explicação geral da correção.
        # Futuramente essa análise será gerada pela IA.
        # ====================================================
        st.subheader("🧠 Análise geral")

        st.write(resultado["analise_geral"])

        # ====================================================
        # 10. PONTOS FORTES E PONTOS A MELHORAR
        # Usamos duas colunas para reduzir rolagem e comparar melhor.
        # ====================================================
        col_fortes, col_melhorar = st.columns(2)

        with col_fortes:
            st.subheader("🌟 Pontos fortes")

            for ponto in resultado["pontos_fortes"]:
                st.write(f"- {ponto}")

        with col_melhorar:
            st.subheader("🔧 Pontos a melhorar")

            for ponto in resultado["pontos_melhorar"]:
                st.write(f"- {ponto}")

        # ====================================================
        # 11. PRÓXIMA ETAPA DO PROJETO
        # Esta mensagem mostra que o protótipo ainda será conectado ao Foundry.
        # ====================================================
        st.info(
            "Nesta fase, os resultados são simulados. "
            "Na próxima etapa, este front-end será conectado ao agente criado no Microsoft Foundry."
        )