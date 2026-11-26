import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.triage_engine import triage_ticket

cases = [
    ("1", "Não consigo finalizar nenhuma venda desde ontem. Todos os meus clientes estão sendo afetados.", "Instabilidade", "Crítica"),
    ("2", "Como faço para alterar meu e-mail cadastrado?", "Conta/Acesso", "Baixa"),
    ("3", "Fiz um PIX há duas horas e o pagamento ainda não apareceu na minha conta.", "Pagamento", "Alta"),
    ("4", "Minha API está retornando erro 500 em todas as requisições e a integração parou de funcionar.", "Integração", "Alta"),
    ("5", "Meu dinheiro não caiu ainda.", "Outro", "Média"),
]
for i, text, expected_cat, expected_priority in cases:
    r = triage_ticket(text)
    ok = r["categoria"] == expected_cat and r["prioridade"] == expected_priority
    print(f"Teste {i}: {'PASSOU' if ok else 'FALHOU'}")
    print(f"  Esperado: {expected_cat} / {expected_priority}")
    print(f"  Obtido:   {r['categoria']} / {r['prioridade']} / {r['nivel_atendimento']} / {r['confianca']:.0%}")
    print(f"  Revisão humana: {r['revisao_humana']}")
    if not ok:
        print(f"  Justificativa: {r['justificativa']}")
