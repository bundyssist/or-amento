
print("--- CONFIGURAÇÃO INICIAL ---")
orcamento_texto = input("Digite o seu orçamento para o mês (R$): ")


orcamento_valido = True
if not orcamento_texto.isdigit():
    orcamento_valido = False

if not orcamento_valido:
    print("Erro! Tente novamente rodando o programa desde o início com um valor válido.")

    orcamento = 0.0
if orcamento_valido:
    orcamento = float(orcamento_texto)

print("-" * 40)
gastos_desejados_texto = input("Quantos gastos você deseja cadastrar hoje? ")

if not gastos_desejados_texto.isdigit():
    print("Erro! Quantidade inválida. O programa será encerrado.")
    total_gastos_desejados = 0
if gastos_desejados_texto.isdigit():
    total_gastos_desejados = int(gastos_desejados_texto)
print("-" * 40)


total_geral = 0.0
maior_gasto = 0.0
menor_gasto = 0.0
gastos_validos_contabilizados = 0

gasto_alimentacao = 0.0
gasto_transporte = 0.0
gasto_lazer = 0.0
gasto_estudo = 0.0
gasto_outros = 0.0


for i in range(1, total_gastos_desejados * 10 + 1):
    
    if gastos_validos_contabilizados == total_gastos_desejados:
        break

    print(f"\n--- Cadastro do {gastos_validos_contabilizados + 1}º Gasto ---")
    valor_texto = input("Digite o valor do gasto (R$ apenas inteiros): ")
    
    
    if not valor_texto.isdigit():
        print("Erro! Tente novamente.")
        continue # Pula o resto deste ciclo e vai para a próxima tentativa

    valor = float(valor_texto)

  
    print("Categorias disponíveis:")
    print("1 - Alimentação | 2 - Transporte | 3 - Lazer | 4 - Estudo | 5 - Outros")
    categoria = input("Escolha o número da categoria: ")

    
    if categoria == "1":
        gasto_alimentacao = gasto_alimentacao + valor
    if categoria == "2":
        gasto_transporte = gasto_transporte + valor
    if categoria == "3":
        gasto_lazer = gasto_lazer + valor
    if categoria == "4":
        gasto_estudo = gasto_estudo + valor
    if categoria == "5":
        gasto_outros = gasto_outros + valor
    if categoria != "1" and categoria != "2" and categoria != "3" and categoria != "4" and categoria != "5":
        print("Categoria inválida! O valor será somado em 'Outros'.")
        gasto_outros = gasto_outros + valor

   
    total_geral = total_geral + valor

    
    gastos_validos_contabilizados = gastos_validos_contabilizados + 1


    if gastos_validos_contabilizados == 1:
        maior_gasto = valor
        menor_gasto = valor
    
    if gastos_validos_contabilizados > 1:
        if valor > maior_gasto:
            maior_gasto = valor
        if valor < menor_gasto:
            menor_gasto = valor


media_gastos = 0.0
if gastos_validos_contabilizados > 0:
    media_gastos = total_geral / gastos_validos_contabilizados


if total_gastos_desejados > 0:
    print("\n" + "="*40)
    print("        RESUMO DO MÊS        ")
    print("="*40)

    print(f"Total gasto no mês: R$ {total_geral:.2f}")
    print(f"Média de gastos por item: R$ {media_gastos:.2f}")
    print(f"Maior gasto registrado: R$ {maior_gasto:.2f}")
    print(f"Menor gasto registrado: R$ {menor_gasto:.2f}")

    print("\n--- Gasto por Categoria ---")
    print(f"Alimentação: R$ {gasto_alimentacao:.2f}")
    print(f"Transporte: R$ {gasto_transporte:.2f}")
    print(f"Lazer: R$ {gasto_lazer:.2f}")
    print(f"Estudo: R$ {gasto_estudo:.2f}")
    print(f"Outros: R$ {gasto_outros:.2f}")

    print("\n--- Situação do Orçamento ---")
    if total_geral > orcamento:
        print("⚠️ ATENÇÃO: Você PASSOU do orçamento estipulado!")
    if total_geral <= orcamento:
        print("✅ PARABÉNS: Você ficou DENTRO do orçamento estipulado!")
    print("="*40)