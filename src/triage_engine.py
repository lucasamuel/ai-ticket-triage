import re
from .rules import CATEGORIES, PRIORITY_RULES, SLA, IMPACT_MAP

def normalize(text):
    return re.sub(r"\s+", " ", text.lower().strip())

def score_categories(text):
    scores = {c: 0.0 for c in CATEGORIES}
    evidence = {c: [] for c in CATEGORIES}
    for category, keywords in CATEGORIES.items():
        for phrase, weight in keywords.items():
            if phrase in text:
                scores[category] += weight
                evidence[category].append(phrase)
    return scores, evidence

def classify_priority(text, category, score):
    for priority in ("Crítica", "Alta", "Média"):
        if any(term in text for term in PRIORITY_RULES[priority]):
            return priority
    if category == "Dúvida" or text.startswith(("como ", "onde ", "qual ", "posso ", "gostaria de ")):
        return "Baixa"
    if score >= 3:
        return "Média"
    return "Baixa"

def confidence(top_score, second_score, evidence_count, text_length, ambiguous):
    if top_score == 0:
        return 0.20
    evidence_factor = min(evidence_count / 3, 1) * 0.40
    margin_factor = min(max(top_score - second_score, 0) / 4, 1) * 0.40
    length_factor = min(text_length / 160, 1) * 0.20
    value = 0.20 + evidence_factor + margin_factor + length_factor
    if ambiguous:
        value -= 0.15
    return max(0.15, min(value, 0.98))

def sentiment(text):
    negative = ["erro", "falha", "problema", "não consigo", "nao consigo",
                "travando", "fora do ar", "perdendo", "urgente",
                "não funciona", "nao funciona"]
    positive = ["obrigado", "perfeito", "resolvido", "funcionou"]
    if any(x in text for x in negative):
        return "Negativo"
    if any(x in text for x in positive):
        return "Positivo"
    return "Neutro"

def response(category):
    responses = {
        "Instabilidade": "Olá! Entendi o impacto da situação. Vou verificar a ocorrência relacionada ao problema informado e validar os próximos passos para normalizar o funcionamento.",
        "Pagamento": "Olá! Entendi a situação. Vou verificar o status da transação informada e validar o que pode ter ocorrido para orientar você sobre os próximos passos.",
        "Conta/Acesso": "Olá! Entendi. Vou verificar a situação de acesso à sua conta e orientar você sobre o procedimento adequado.",
        "Integração": "Olá! Entendi o problema na integração. Vou verificar os dados informados e os próximos passos para identificar a origem da falha.",
        "Financeiro": "Olá! Entendi a situação. Vou verificar os dados financeiros relacionados ao seu caso e orientar você sobre os próximos passos.",
        "Dúvida": "Olá! Claro. Vou orientar você sobre o procedimento necessário para realizar essa ação."
    }
    return responses.get(category, "Olá! Entendi a situação. Vou analisar o caso para identificar a melhor forma de orientar você.")

def triage_ticket(ticket):
    text = normalize(ticket)
    scores, evidence = score_categories(text)
    ordered = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top, top_score = ordered[0]
    second, second_score = ordered[1]

    if top_score == 0:
        category = "Outro"
        priority = "Média"
        confidence_value = 0.20
        revision = True
        terms = []
        evidence_text = "Nenhuma evidência relevante encontrada."
        justification = "Não foram encontradas evidências suficientes para determinar uma categoria com segurança. Revisão humana recomendada."
        level = "N1"
    else:
        category = top
        priority = classify_priority(text, category, top_score)
        terms = evidence[category]
        ambiguous = second_score > 0 and (top_score - second_score) < 1.5
        confidence_value = confidence(top_score, second_score, len(terms), len(text), ambiguous)
        revision = confidence_value < 0.60 or ambiguous
        evidence_text = ", ".join(terms)
        justification = (
            f"O ticket apresenta evidências associadas à categoria '{category}' ({evidence_text}). "
            f"A prioridade foi definida como {priority} com base no impacto identificado."
        )
        if ambiguous:
            justification += f" Há também sinais de '{second}', portanto a classificação deve ser revisada."
        if revision and not ambiguous:
            justification += " A confiança está abaixo do limite definido; revisão humana recomendada."
        level = "N2" if priority == "Crítica" or category in ("Instabilidade", "Pagamento", "Financeiro", "Integração") else "N1"

    return {
        "categoria": category, "prioridade": priority, "impacto": IMPACT_MAP[priority],
        "sentimento": sentiment(text), "nivel_atendimento": level,
        "sla_sugerido": SLA[priority], "confianca": confidence_value,
        "revisao_humana": revision, "justificativa": justification,
        "evidencia": evidence_text, "termos_identificados": terms,
        "pontuacao_categoria": top_score, "pontuacao_segunda_categoria": second_score,
        "margem_decisao": top_score - second_score,
        "proximos_passos": [
            "Validar o contexto e os dados informados no ticket.",
            "Verificar histórico, ocorrência ou transação relacionada.",
            "Orientar o cliente ou escalar para o nível adequado."
        ],
        "resposta_sugerida": response(category)
    }
