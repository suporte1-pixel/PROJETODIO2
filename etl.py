import csv
import json

# ==================== EXTRAÇÃO ====================
usuarios = [
    {"nome": "João Silva",  "conta": "1234-5", "cartao": "1234 5678 9012 3456"},
    {"nome": "Maria Santos","conta": "5678-9", "cartao": "9876 5432 1098 7654"},
    {"nome": "Pedro Souza", "conta": "9012-3", "cartao": "1111 2222 3333 4444"},
]

print("=== EXTRAÇÃO ===")
for u in usuarios:
    print(f"  Carregado: {u['nome']}")

# ==================== TRANSFORMAÇÃO ====================
def gerar_mensagem(usuario):
    return (
        f"Olá, {usuario['nome']}! "
        f"Sua conta {usuario['conta']} está ativa. "
        f"Aproveite nossas ofertas exclusivas para clientes Santander!"
    )

print("\n=== TRANSFORMAÇÃO ===")
for u in usuarios:
    u["mensagem"] = gerar_mensagem(u)
    print(f"  Mensagem gerada para: {u['nome']}")

# ==================== CARREGAMENTO ====================
with open("/home/claude/etl-santander/resultado.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["nome", "conta", "cartao", "mensagem"])
    writer.writeheader()
    writer.writerows(usuarios)

with open("/home/claude/etl-santander/resultado.json", "w", encoding="utf-8") as f:
    json.dump(usuarios, f, ensure_ascii=False, indent=2)

print("\n=== CARREGAMENTO ===")
print("  Salvo: resultado.csv")
print("  Salvo: resultado.json")

print("\n=== RESULTADO FINAL ===")
for u in usuarios:
    print(f"\n  {u['nome']} | Conta: {u['conta']}")
    print(f"  Mensagem: {u['mensagem']}")
