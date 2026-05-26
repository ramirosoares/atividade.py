# ============================================================
#  VALIDAÇÃO DE NOTAS DE UMA TURMA
#  Autor: solução gerada para fins didáticos
# ============================================================
#
#  Estrutura de repetição utilizada:
#   - for externo  → percorre os 10 alunos
#   - for interno  → controla as 3 notas de cada aluno
#   - while        → valida cada nota (intervalo 0–10)
# ============================================================

# Lista com os nomes dos 10 alunos da turma
alunos = [
    "Alice", "Bruno", "Carla", "Diego", "Elena",
    "Felipe", "Gabriela", "Henrique", "Isabela", "João"
]

# Dicionário que armazenará as notas lançadas: { nome: [n1, n2, n3] }
registro = {}

# ----------------------------------------------------------
# FOR EXTERNO — percorre cada aluno da lista
# ----------------------------------------------------------
for aluno in alunos:

    print(f"\n{'='*40}")
    print(f"  Aluno: {aluno}")
    print(f"{'='*40}")

    notas = []  # lista temporária para as 3 notas do aluno atual

    # ----------------------------------------------------------
    # FOR INTERNO — controla as 3 notas (índices 0, 1, 2)
    # ----------------------------------------------------------
    for numero_nota in range(1, 4):   # gera 1, 2, 3

        # ----------------------------------------------------------
        # WHILE — repete até a nota ser válida (0 ≤ nota ≤ 10)
        # ----------------------------------------------------------
        while True:
            try:
                # Solicita a nota ao professor
                entrada = input(f"  Digite a {numero_nota}ª nota: ")
                nota = float(entrada)   # aceita decimais (ex.: 7.5)

                # Condição de rejeição: fora do intervalo permitido
                if nota < 0 or nota > 10:
                    print("  ⚠  Nota inválida! Deve estar entre 0 e 10. Tente novamente.")
                    # O while continua → solicita a nota de novo
                else:
                    # Nota válida: sai do while e registra
                    notas.append(nota)
                    break   # encerra o while para esta nota

            except ValueError:
                # Captura entradas não numéricas (letras, símbolos…)
                print("  ⚠  Entrada inválida! Digite um número. Tente novamente.")

    # Após o for interno, as 3 notas foram coletadas e validadas
    registro[aluno] = notas

# ----------------------------------------------------------
# EXIBIÇÃO DO RELATÓRIO FINAL
# ----------------------------------------------------------
print("\n\n" + "="*50)
print("          RELATÓRIO FINAL DA TURMA")
print("="*50)
print(f"{'Aluno':<12} {'N1':>5} {'N2':>5} {'N3':>5} {'Média':>7}")
print("-"*50)

for aluno, notas in registro.items():
    media = sum(notas) / len(notas)
    situacao = "✓ Aprovado" if media >= 5 else "✗ Reprovado"
    print(
        f"{aluno:<12} "
        f"{notas[0]:>5.1f} "
        f"{notas[1]:>5.1f} "
        f"{notas[2]:>5.1f} "
        f"{media:>7.2f}  {situacao}"
    )

print("="*50)
