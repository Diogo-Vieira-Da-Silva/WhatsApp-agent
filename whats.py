import os
from pathlib import Path
import time
import urllib.parse
import pandas as pd
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

numero_destino = "5551989345298"

base_dir = Path(__file__).resolve().parent
caminho_excel = base_dir / "Envios.xlsx"
pasta_arquivos = base_dir / "arquivos"

navegador = webdriver.Chrome()
navegador.get("https://web.whatsapp.com")

espera_longa = WebDriverWait(navegador, 90)
espera_curta = WebDriverWait(navegador, 15)

# Aguarda o WhatsApp Web carregar após o login / QR Code
espera_longa.until(EC.presence_of_element_located((By.ID, "side")))
time.sleep(2)

tabela = pd.read_excel(caminho_excel)
tabela["telefone"] = numero_destino
print(tabela[["nome", "mensagem", "arquivo", "telefone"]])


def clicar_enviar_texto(driver, wait):
  seletores_botao = [
      (By.CSS_SELECTOR, "footer button[aria-label='Enviar']"),
      (By.CSS_SELECTOR, "footer button[aria-label='Send']"),
      (By.CSS_SELECTOR, "footer span[data-icon='send']"),
      (
          By.XPATH,
          '//*[@id="main"]/footer/div[1]/div/span[2]/div/div[2]/div[2]/button',
      ),
  ]
  for by, seletor in seletores_botao:
    elementos = driver.find_elements(by, seletor)
    if elementos:
      elementos[0].click()
      return

  # Alternativa: envia ENTER diretamente no campo de texto do rodapé
  campo_texto = wait.until(
      EC.element_to_be_clickable(
          (By.CSS_SELECTOR, "footer div[contenteditable='true']")
      )
  )
  campo_texto.send_keys(Keys.ENTER)


for linha in tabela.index:
  nome = tabela.loc[linha, "nome"]
  mensagem = str(tabela.loc[linha, "mensagem"])
  arquivo = tabela.loc[linha, "arquivo"]
  telefone = tabela.loc[linha, "telefone"]

  texto = mensagem.replace("fulano", str(nome))
  texto_codificado = urllib.parse.quote(texto)

  link = f"https://web.whatsapp.com/send?phone={telefone}&text={texto_codificado}"
  navegador.get(link)

  try:
    # Aguarda a barra lateral e o campo de mensagem da conversa carregarem
    espera_longa.until(EC.presence_of_element_located((By.ID, "side")))
    campo_msg = espera_longa.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "footer div[contenteditable='true']")
        )
    )
    time.sleep(1.5)

    # Garante que o texto chegou ao campo antes de enviar
    if campo_msg.text.strip() or texto:
      clicar_enviar_texto(navegador, espera_curta)

    # Envio de arquivo, quando houver (diferente de "N")
    if pd.notna(arquivo) and str(arquivo).strip().upper() != "N":
      caminho_completo = str(
          (pasta_arquivos / str(arquivo).strip()).resolve()
      )

      botao_anexar = espera_curta.until(
          EC.element_to_be_clickable((
              By.CSS_SELECTOR,
              "footer div[aria-label='Anexar'], footer div[aria-label='Attach'], footer span[data-icon='plus'], footer span[data-icon='clip']",
          ))
      )
      botao_anexar.click()

      input_arquivo = espera_curta.until(
          EC.presence_of_element_located(
              (By.CSS_SELECTOR, "footer input[type='file']")
          )
      )
      input_arquivo.send_keys(caminho_completo)

      botao_enviar_midia = espera_curta.until(
          EC.element_to_be_clickable((
              By.CSS_SELECTOR,
              "div[aria-label='Enviar'], div[aria-label='Send'], span[data-icon='send']",
          ))
      )
      botao_enviar_midia.click()

    print(f"Linha {linha} ({nome}) processada.")
    time.sleep(5)

  except TimeoutException:
    print(
        f"Tempo esgotado na linha {linha} ({nome}) — número inválido ou tela"
        " demorou a carregar."
    )
  except Exception as erro:
    print(f"Erro na linha {linha} ({nome}): {erro}")