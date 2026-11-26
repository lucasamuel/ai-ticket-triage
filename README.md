# AI Ticket Triage — V1.2.1

Versão de refinamento do protótipo de triagem.

## Melhorias
- reconhecimento de intenções de venda bloqueada;
- prioridade baseada em impacto, não em palavras genéricas como "alterar";
- maior peso para o objeto do ticket (ex.: e-mail → Conta/Acesso);
- confiança mais conservadora;
- sinalização explícita de revisão humana quando não há evidência suficiente;
- testes de regressão para os 5 casos-base;
- histórico e resumo de sessão preservados.

## Rodar
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Para rodar os testes:
```bash
python tests/test_triage.py
```

## Limitação
O histórico ainda existe somente durante a sessão atual. A próxima evolução pode usar SQLite para persistência.

## Próxima evolução
V2: adicionar interpretação por LLM e comparar a classificação semântica com as regras determinísticas.

## Casos de regressão V1.2.1
1. Venda bloqueada → Instabilidade / Crítica / N2
2. Alteração de e-mail → Conta/Acesso / Baixa / N1
3. PIX não identificado → Pagamento / Alta / N2
4. API 500 → Integração / Alta / N2
5. "Meu dinheiro não caiu ainda." → Outro / Média / N1 + revisão humana
