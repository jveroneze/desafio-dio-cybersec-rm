import os
from cryptography.fernet import Fernet, InvalidToken


def carregar_chave(caminho_chave="chave.key"):
  """Carrega a chave secreta usada na criptografia."""
  if not os.path.exists(caminho_chave):
    raise FileNotFoundError(
        f"Arquivo de chave '{caminho_chave}' não encontrado."
    )
  with open(caminho_chave, "rb") as arquivo_chave:
    return arquivo_chave.read()


def descriptografar_arquivo(caminho_criptografado, caminho_chave="chave.key"):
  """Descriptografa um arquivo .enc e salva o arquivo original restaurado."""
  if not os.path.exists(caminho_criptografado):
    raise FileNotFoundError(
        f"Arquivo criptografado '{caminho_criptografado}' não encontrado."
    )

  chave = carregar_chave(caminho_chave)
  f = Fernet(chave)

  with open(caminho_criptografado, "rb") as file:
    dados_criptografados = file.read()

  try:
    dados_descriptografados = f.decrypt(dados_criptografados)
  except InvalidToken:
    print("Erro: Chave inválida ou arquivo corrompido/adulterado.")
    return

  # Define o nome de saída removendo ".enc" do final (se existir)
  if caminho_criptografado.endswith(".enc"):
    arquivo_saida = caminho_criptografado[:-4]
  else:
    arquivo_saida = caminho_criptografado + ".dec"

  with open(arquivo_saida, "wb") as file:
    file.write(dados_descriptografados)

  print(f"Arquivo descriptografado com sucesso: {arquivo_saida}")


# --- Exemplo de uso ---
if __name__ == "__main__":
  try:
    descriptografar_arquivo("segredo.txt.enc", caminho_chave="chave.key")
  except FileNotFoundError as e:
    print(f"Erro de arquivo: {e}")
