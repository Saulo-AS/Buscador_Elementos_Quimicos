from banco import elementos_quimicos, mapa_acentos, alfabeto
from tabela import mostra_tabela

def limpar_acentos(texto):
  novo_elemento_input = ""
  for A in texto:
    if A in mapa_acentos:
      novo_elemento_input += mapa_acentos[A]
    elif A in alfabeto:
      novo_elemento_input += A
    else:
      print(
          "ERRO a palavra contém caracteres que não estão no alfabeto pt-BR."
          f" Caractere: {A}"
      )
      return None
  return novo_elemento_input


def buscar_elemento(novo_elemento_input):
  if novo_elemento_input in elementos_quimicos:
    print(elementos_quimicos[novo_elemento_input])
  else:
    print("Elemento não encontrado.")


while True:
  try:  
    print("\n=====BUSCADOR DE ELEMENTOS QUÍMICOS=====")
    print("1 - Mostrar tabela periódica completa")
    print("2 - Buscar elementos")
    escolha = input(": ")
    if escolha == "1":
      mostra_tabela()
    elif escolha == "2":
      elemento_input = (
          input("\nDigite qual elemento deseja procurar (ou 'sair' para encerrar): ")
          .lower()
          .strip()
      )

      if elemento_input in ("sair", "exit", "q"):
        print("Encerrando o detector. Até mais!")
        break

      novo_elemento_input = limpar_acentos(elemento_input)

      if novo_elemento_input is not None:
        buscar_elemento(novo_elemento_input)
    else:
      print("ESCOLHA INVÁLIDA")
  except KeyboardInterrupt:
    print("\nPrograma interrompido.")
    break