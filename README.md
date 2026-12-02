# PDF to Excel Automation

Aplicação web desenvolvida em Python para automatizar a extração de tabelas de arquivos PDF e sua conversão para planilhas Excel.

## Sobre o projeto

O projeto foi desenvolvido para reduzir o trabalho manual de extração e organização de informações presentes em documentos PDF.

Utilizando Streamlit, pdfplumber e Pandas, a aplicação permite importar múltiplos arquivos, identificar automaticamente o modelo do documento, extrair os dados encontrados e disponibilizá-los em formato Excel.

A solução utiliza classificadores específicos para reconhecer dois formatos de relatório, direcionando cada documento para seu respectivo extrator.

## Funcionalidades

- Upload de múltiplos arquivos PDF.
- Leitura e processamento de documentos com pdfplumber.
- Identificação automática do tipo de relatório.
- Extração de tabelas de todas as páginas dos documentos.
- Tratamento de colunas vazias e duplicadas.
- Consolidação dos dados extraídos em DataFrames.
- Visualização prévia dos dados diretamente na interface.
- Exportação dos resultados para Excel (`.xlsx`).
- Download individual das planilhas geradas.
- Identificação de documentos não reconhecidos.
- Aviso quando nenhum dado é encontrado.

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| Streamlit | Interface web |
| pdfplumber | Leitura e extração de tabelas de PDFs |
| Pandas | Manipulação e organização dos dados |
| OpenPyXL | Geração de arquivos Excel |

## Arquitetura do projeto

```text
automation-streamlit-pdf-to-excel/
├── extractors/
│   ├── tipo1.py
│   └── tipo2.py
├── app.py
├── exporter.py
├── pdf_classifier.py
├── pdf_loader.py
└── requirements.txt
```

### Organização dos módulos

| Arquivo | Responsabilidade |
|---|---|
| `app.py` | Interface, fluxo principal e integração dos módulos |
| `pdf_loader.py` | Carregamento dos arquivos PDF |
| `pdf_classifier.py` | Identificação do modelo do documento |
| `exporter.py` | Conversão dos dados para Excel |
| `extractors/tipo1.py` | Extração de tabelas do primeiro modelo |
| `extractors/tipo2.py` | Extração de tabelas do segundo modelo |

## Fluxo de processamento

1. O usuário importa um ou mais arquivos PDF.
2. A aplicação carrega os documentos.
3. O classificador analisa o conteúdo textual das primeiras páginas.
4. O documento é identificado conforme os padrões reconhecidos.
5. O extrator correspondente processa as tabelas das páginas.
6. Os dados são organizados utilizando Pandas.
7. A aplicação apresenta uma prévia das informações.
8. O resultado é disponibilizado para download em Excel.

## Como executar o projeto

### Pré-requisitos

- Python 3.10 ou superior.
- pip.

### 1. Clone o repositório

```bash
git clone https://github.com/cleanthob/automation-streamlit-pdf-to-excel.git
```

### 2. Acesse a pasta

```bash
cd automation-streamlit-pdf-to-excel
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
streamlit run app.py
```

A aplicação será disponibilizada no endereço local informado pelo Streamlit, normalmente:

```text
http://localhost:8501
```

## Limitações atuais

- O classificador reconhece dois padrões específicos de relatórios.
- A extração depende da presença de tabelas identificáveis no PDF.
- Documentos com estruturas diferentes dos modelos implementados não são reconhecidos automaticamente.
- PDFs digitalizados como imagens podem exigir uma etapa adicional de OCR.

## Objetivo

Projeto desenvolvido para demonstrar conhecimentos em Python, automação de processos, extração de dados, manipulação de documentos PDF e geração de planilhas Excel.

---

Desenvolvido por **Cleantho Beltrão**.

[GitHub](https://github.com/cleanthob) · [LinkedIn](https://www.linkedin.com/in/cleantho-beltrao/)
