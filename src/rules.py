CATEGORIES = {
    "Instabilidade": {
        "não consigo finalizar nenhuma venda": 7.0, "nao consigo finalizar nenhuma venda": 7.0,
        "não consigo finalizar vendas": 6.0, "nao consigo finalizar vendas": 6.0,
        "não consigo concluir uma venda": 6.0, "nao consigo concluir uma venda": 6.0,
        "não consigo concluir vendas": 6.0, "nao consigo concluir vendas": 6.0,
        "não consigo realizar vendas": 6.0, "nao consigo realizar vendas": 6.0,
        "não consigo vender": 7.0, "nao consigo vender": 7.0,
        "perdendo vendas": 7.0, "perdi vendas": 7.0, "vendas paradas": 7.0,
        "venda bloqueada": 6.0, "finalizar venda": 4.0, "finalizar vendas": 4.0,
        "fora do ar": 5.0, "indisponível": 5.0, "indisponivel": 5.0,
        "travando": 2.5, "lento": 1.5, "lentidão": 1.5, "lentidao": 1.5,
        "não funciona": 2.5, "nao funciona": 2.5, "checkout": 1.5,
        "erro": 1.5, "falha": 1.5
    },
    "Pagamento": {
        "pagamento": 4.0, "pix": 4.0, "cartão": 4.0, "cartao": 4.0,
        "cobrança": 3.0, "cobranca": 3.0, "cobrado": 3.0,
        "transação": 3.0, "transacao": 3.0, "pagamento não apareceu": 5.0,
        "pagamento não caiu": 5.0, "pagamento pendente": 4.0
    },
    "Conta/Acesso": {
        "e-mail": 4.0, "email": 4.0, "e-mail cadastrado": 5.0, "email cadastrado": 5.0,
        "login": 4.0, "senha": 4.0, "acesso": 3.0, "acessar": 3.0,
        "entrar na conta": 4.0, "recuperar senha": 4.0
    },
    "Configuração": {
        "configurar": 2.0, "configuração": 2.0, "configuracao": 2.0,
        "ativar": 2.0, "desativar": 2.0
    },
    "Financeiro": {
        "saque": 4.0, "repasse": 4.0, "comissão": 4.0, "comissao": 4.0,
        "saldo": 2.5, "reembolso": 3.0
    },
    "Integração": {
        "api": 5.0, "webhook": 5.0, "integração": 5.0, "integracao": 5.0,
        "endpoint": 4.0, "requisição": 3.0, "requisicao": 3.0, "erro 500": 5.0
    },
    "Dúvida": {
        "como faço": 1.0, "onde encontro": 1.0, "onde fica": 1.0,
        "gostaria de saber": 1.0, "qual o procedimento": 1.0
    }
}

PRIORITY_RULES = {
    "Crítica": [
        "não consigo vender", "nao consigo vender", "não consigo finalizar nenhuma venda",
        "nao consigo finalizar nenhuma venda", "não consigo finalizar vendas",
        "nao consigo finalizar vendas", "perdendo vendas", "perdi vendas",
        "vendas paradas", "fora do ar", "indisponível", "indisponivel",
        "todos os clientes", "nenhum cliente", "operação parada", "operacao parada"
    ],
    "Alta": [
        "erro 500", "api", "webhook", "pagamento", "pix", "saque", "repasse",
        "comissão", "comissao", "cobrança", "cobranca", "integração", "integracao",
        "não consigo", "nao consigo", "não funciona", "nao funciona"
    ],
    "Média": [
        "lento", "lentidão", "lentidao", "travando", "erro", "falha", "problema parcial"
    ]
}

SLA = {"Crítica": "1 hora", "Alta": "2 horas", "Média": "8 horas", "Baixa": "24 horas"}

IMPACT_MAP = {
    "Crítica": "Impacto direto na operação ou na capacidade de realizar vendas.",
    "Alta": "Impacto financeiro ou funcional relevante.",
    "Média": "Impacto operacional moderado ou possibilidade de contorno.",
    "Baixa": "Sem impacto operacional imediato identificado."
}
