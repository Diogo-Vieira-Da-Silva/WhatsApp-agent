Python script that reads an Excel spreadsheet (`Envios.xlsx`), personalizes messages by replacing `fulano` with each row's `nome`, opens chats via `https://web.whatsapp.com/send` in Google Chrome using Selenium, and sends the message (plus a file from `arquivos/` when specified).

### Folder structure

```text
project/
├── whats.py
├── Envios.xlsx
├── README.md
└── arquivos/
    └── pythonimpressionador.png
```

### Prerequisites and installation

1. Make sure **Google Chrome** is installed on your machine.
2. Install the required packages in your terminal:

```bash
pip install selenium pandas openpyxl
```

### Setup and usage

1. Place `Envios.xlsx` in the same folder as `whats.py` with the columns `nome`, `mensagem`, `arquivo`, and `telefone`.
2. Include `fulano` inside `mensagem` wherever the contact's name should be inserted.
3. Set `arquivo` to `N` when no attachment is needed, or provide a filename located inside `arquivos/` (for example, `pythonimpressionador.png`).
4. Run the script:

```bash
python whats.py
```

5. When prompted, scan the WhatsApp Web QR code in the Chrome window opened by Selenium and wait for it to load.

### Important notes

* Unofficial WhatsApp Web automation can carry account restriction or ban risks; use the official WhatsApp API for bulk messaging or official bots.
* Frequent WhatsApp Web UI updates may require updating element selectors/XPaths or wait durations.

---

----------------------------------------------------------TRADUÇÃO------------------------------------------------

Script em Python que lê uma planilha Excel (`Envios.xlsx`), personaliza mensagens substituindo o marcador `fulano` pelo nome de cada linha, abre conversas via `https://web.whatsapp.com/send` no Google Chrome usando Selenium e envia a mensagem (e um arquivo da pasta `arquivos/`, quando especificado).

### Estrutura de pastas

```text
projeto/
├── whats.py
├── Envios.xlsx
├── README.md
└── arquivos/
    └── pythonimpressionador.png
```

### Pré-requisitos e instalação

1. Tenha o **Google Chrome** instalado no computador.
2. Instale as dependências no terminal:

```bash
pip install selenium pandas openpyxl
```

### Como configurar e executar

1. Coloque `Envios.xlsx` na mesma pasta de `whats.py` e garanta que contenha as colunas `nome`, `mensagem`, `arquivo` e `telefone`.
2. Na coluna `mensagem`, use `fulano` onde o nome de cada contato deve aparecer.
3. Na coluna `arquivo`, use `N` quando não houver anexo ou informe o nome do arquivo salvo dentro da pasta `arquivos/` (por exemplo, `pythonimpressionador.png`).
4. Execute o script:

```bash
python whats.py
```

5. Na primeira execução (ou quando solicitado), escaneie o QR Code do WhatsApp Web na janela do Chrome aberta pelo Selenium e aguarde o carregamento.

### Avisos importantes

* Automação não oficial do WhatsApp Web pode levar a restrições ou bloqueios na conta; para uso em escala ou bots oficiais, utilize a API oficial do WhatsApp.
* Alterações frequentes na interface do WhatsApp Web podem exigir ajustes nos seletores/XPaths ou nos tempos de espera.

-------------------------------------------------TRADDUCIÓN-------------------------------------------------------



Script en Python que lee una hoja de cálculo de Excel (`Envios.xlsx`), personaliza los mensajes reemplazando `fulano` por el valor de `nome` en cada fila, abre los chats mediante `https://web.whatsapp.com/send` en Google Chrome con Selenium y envía el mensaje (y un archivo de la carpeta `arquivos/` cuando corresponda).

### Estructura de carpetas

```text
proyecto/
├── whats.py
├── Envios.xlsx
├── README.md
└── arquivos/
    └── pythonimpressionador.png
```

### Requisitos e instalación

1. Asegúrate de tener **Google Chrome** instalado en el equipo.
2. Instala las dependencias desde la terminal:

```bash
pip install selenium pandas openpyxl
```

### Configuración y ejecución

1. Guarda `Envios.xlsx` en la misma carpeta que `whats.py` con las columnas `nome`, `mensagem`, `arquivo` y `telefone`.
2. Escribe `fulano` dentro de `mensagem` en el lugar donde deba ir el nombre.
3. Usa `N` en `arquivo` cuando no haya adjunto o indica el nombre de un archivo guardado dentro de `arquivos/` (por ejemplo, `pythonimpressionador.png`).
4. Ejecuta el script:

```bash
python whats.py
```

5. Escanea el código QR de WhatsApp Web en la ventana de Chrome abierta por Selenium cuando sea necesario y espera a que cargue.

### Notas importantes

* La automatización no oficial de WhatsApp Web puede implicar riesgos de restricción o bloqueo de cuenta; para envíos masivos o bots oficiales, emplea la API oficial de WhatsApp.
* Los cambios periódicos en la interfaz de WhatsApp Web pueden requerir actualizar los selectores/XPaths o los tiempos de espera.