from cryptography.fernet import Fernet


# 1. Gerar e salvar uma chave de criptografia
def gerar_chave(caminho_chave="chave.key"):
  chave = Fernet.generate_key()
  with open(caminho_chave, "wb") as arquivo_chave:
    arquivo_chave.write(chave)
  print(f"Chave salva em: {caminho_chave}")


# 2. Carregar a chave salva
def carregar_chave(caminho_chave="chave.key"):
  return open(caminho_chave, "rb").read()


# 3. Criptografar um arquivo
def criptografar_arquivo(caminho_arquivo, caminho_chave="chave.key"):
  chave = carregar_chave(caminho_chave)
  f = Fernet(chave)

  with open(caminho_arquivo, "rb") as file:
    dados_originais = file.read()

  dados_criptografados = f.encrypt(dados_originais)

  # Salva com a extensão .enc (ou sobrescreve o original)
  arquivo_saida = caminho_arquivo + ".enc"
  with open(arquivo_saida, "wb") as file:
    file.write(dados_criptografados)
  print(f"Arquivo criptografado salvo como: {arquivo_saida}")


# 4. Descriptografar um arquivo
def descriptografar_arquivo(caminho_criptografado, caminho_chave="chave.key"):
  chave = carregar_chave(caminho_chave)
  f = Fernet(chave)

  with open(caminho_criptografado, "rb") as file:
    dados_criptografados = file.read()

  dados_descriptografados = f.decrypt(dados_criptografados)

  # Remove a extensão .enc para restaurar o nome
  arquivo_saida = caminho_criptografado.replace(".enc", "")
  with open(arquivo_saida, "wb") as file:
    file.write(dados_descriptografados)
  print(f"Arquivo descriptografado salvo como: {arquivo_saida}")


# --- Exemplo de uso ---
if __name__ == "__main__":
  # Criando um arquivo de teste
  with open("segredo.txt", "w", encoding="utf-8") as f:
    f.write("Estes são dados confidenciais!")

  gerar_chave()
  criptografar_arquivo("segredo.txt")

  # Para testar a descriptografia, apague ou renomeie o segredo.txt original
  # descriptografar_arquivo("segredo.txt.enc")
