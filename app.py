import streamlit as st
from datetime import datetime
from src.triage_engine import triage_ticket

st.set_page_config(page_title="AI Ticket Triage", page_icon="🎫", layout="wide")
st.title("🎫 AI Ticket Triage")
st.caption("V1.2.1 — classificação por evidências, confiança, revisão humana e histórico")

if "ticket_history" not in st.session_state:
    st.session_state.ticket_history = []

st.markdown("### Nova análise")
ticket = st.text_area("Cole o ticket do cliente", height=180,
                      placeholder="Ex.: Não consigo finalizar nenhuma venda desde ontem. Todos os clientes estão sendo afetados.")

if st.button("🔎 Analisar ticket", type="primary", use_container_width=True):
    if not ticket.strip():
        st.warning("Digite ou cole um ticket antes de analisar.")
        st.stop()
    result = triage_ticket(ticket)
    st.session_state.ticket_history.insert(0, {
        "id": len(st.session_state.ticket_history) + 1,
        "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "ticket": ticket.strip(),
        "result": result
    })
    st.session_state.last_result = result

if "last_result" in st.session_state:
    r = st.session_state.last_result
    st.divider()
    st.markdown("### Resultado da análise")
    a,b,c,d = st.columns(4)
    a.metric("Categoria", r["categoria"])
    b.metric("Prioridade", r["prioridade"])
    c.metric("Nível", r["nivel_atendimento"])
    d.metric("Confiança", f'{r["confianca"]:.0%}')
    if r["revisao_humana"]:
        st.warning("⚠️ Recomenda-se revisão humana: baixa confiança ou ambiguidade.")
    else:
        st.success("✓ Classificação considerada suficientemente clara.")

    a,b = st.columns(2)
    with a:
        st.write(f'**Impacto:** {r["impacto"]}')
        st.write(f'**Sentimento:** {r["sentimento"]}')
    with b:
        st.write(f'**SLA sugerido:** {r["sla_sugerido"]}')
        st.write(f'**Evidências:** {r["evidencia"]}')

    st.markdown("#### Justificativa")
    st.info(r["justificativa"])
    st.markdown("#### Próximos passos")
    for step in r["proximos_passos"]:
        st.write(f"→ {step}")
    st.markdown("#### Resposta sugerida ao cliente")
    st.text_area("Resposta", value=r["resposta_sugerida"], height=130, label_visibility="collapsed")

    with st.expander("🔬 Detalhes do motor de decisão"):
        st.json(r)

st.divider()
st.markdown("### 📊 Resumo da sessão")
history = st.session_state.ticket_history
total = len(history)
high = sum(x["result"]["prioridade"] in ("Alta", "Crítica") for x in history)
human = sum(x["result"]["revisao_humana"] for x in history)
avg = sum(x["result"]["confianca"] for x in history) / total if total else 0
a,b,c,d = st.columns(4)
a.metric("Tickets analisados", total)
b.metric("Alta / Crítica", high)
c.metric("Revisão humana", human)
d.metric("Confiança média", f"{avg:.0%}")

st.markdown("### 🗂️ Tickets analisados")
if not history:
    st.info("Nenhum ticket foi analisado nesta sessão.")
else:
    for item in history:
        r = item["result"]
        label = f'#{item["id"]:03d} · {item["timestamp"]} · {r["categoria"]} · {r["prioridade"]} · {r["confianca"]:.0%}'
        with st.expander(label):
            st.markdown("**Ticket original**")
            st.write(item["ticket"])
            a,b,c,d = st.columns(4)
            a.metric("Categoria", r["categoria"])
            b.metric("Prioridade", r["prioridade"])
            c.metric("Nível", r["nivel_atendimento"])
            d.metric("Confiança", f'{r["confianca"]:.0%}')
            st.write(f'**Impacto:** {r["impacto"]}')
            st.write(f'**SLA:** {r["sla_sugerido"]}')
            st.write(f'**Sentimento:** {r["sentimento"]}')
            st.write(f'**Evidências:** {r["evidencia"]}')
            st.info(r["justificativa"])
            st.markdown("**Próximos passos**")
            for step in r["proximos_passos"]:
                st.write(f"→ {step}")
            st.markdown("**Resposta sugerida**")
            st.write(r["resposta_sugerida"])
            with st.expander("Detalhes técnicos"):
                st.json(r)
    if st.button("🗑️ Limpar histórico da sessão"):
        st.session_state.ticket_history = []
        st.session_state.pop("last_result", None)
        st.rerun()

st.divider()
st.caption("AI Ticket Triage · V1.2.1 · Histórico armazenado somente durante a sessão atual.")
