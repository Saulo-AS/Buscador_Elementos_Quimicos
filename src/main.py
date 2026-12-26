import os
from banco import elementos_quimicos, mapa_acentos, alfabeto
from tabela import mostra_tabela

def limpar_acentos(texto):
  texto_limpo = ""
  for acento in texto:
    if acento in mapa_acentos:
      texto_limpo += mapa_acentos[acento]
    elif acento in alfabeto:
      texto_limpo += acento
    else:
      print(
          "ERRO a palavra contém caracteres que não estão no alfabeto pt-BR."
          f" Caractere: {acento}"
      )
      return None
  return texto_limpo


def buscar_elemento(texto_limpo):
  if texto_limpo in elementos_quimicos:
    elemento = elementos_quimicos[texto_limpo]
    os.system("cls" if os.name == "nt" else "clear")
    print("\n--- FICHA DO ELEMENTO ---")
    print(f"Nome: {elemento['nome']}")
    print(f"Símbolo: {elemento['simbolo']}")
    print(f"Número atômico: {elemento['numero']}")
    print(f"Categoria: {elemento['categoria']}")
  else:
    print("Elemento não encontrado.")


while True:
  try:  
    print("\n=====BUSCADOR DE ELEMENTOS QUÍMICOS=====")
    print("1 - Mostrar tabela periódica completa")
    print("2 - Buscar elementos")
    escolha = input(": ")
    if escolha == "1":
      os.system("cls" if os.name == "nt" else "clear")
      print("=" * 21 + "TABELA PERIÓDICA" + "=" * 21)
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

      texto_limpo = limpar_acentos(elemento_input)

      if texto_limpo is not None:
        buscar_elemento(texto_limpo)
    else:
      print("ESCOLHA INVÁLIDA")
  except KeyboardInterrupt:
    print("\nPrograma interrompido.")
    break