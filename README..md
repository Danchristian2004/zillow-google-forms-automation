# 🏠 Zillow Google Forms Automation

**Automação de coleta de dados imobiliários com preenchimento automático de formulários Google.**

---

## 📋 Sobre o Projeto

Este projeto realiza **web scraping** de imóveis disponíveis no [Zillow Clone](https://appbrewery.github.io/Zillow-Clone/) e preenche automaticamente um **Google Forms** com os dados coletados — tudo sem intervenção manual.

Foram coletados **44 imóveis** em uma única execução, com endereço, preço mensal e link de cada anúncio enviados automaticamente ao formulário.

---

## ⚙️ Funcionalidades

- 🔍 Scraping automático de imóveis (endereço, preço e link)
- 🤖 Preenchimento automático via Selenium
- 📬 Envio sequencial de todas as respostas ao Google Forms
- 📊 Visualização dos dados no Google Sheets integrado ao formulário

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Uso |
|---|---|
| `Python` | Linguagem principal |
| `Requests` | Requisição HTTP para a página do Zillow |
| `BeautifulSoup4` | Parsing e extração do HTML |
| `Selenium` | Automação do navegador (Chrome) |
| `Google Forms` | Destino dos dados coletados |

---

## 🚀 Como Executar

### Pré-requisitos

- Python 3.8+
- Google Chrome instalado
- ChromeDriver compatível com a sua versão do Chrome

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/Danchristian2004/zillow-google-forms-automation.git
cd zillow-google-forms-automation

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute o projeto
python main.py
```

> **Observação:** O script abrirá o Chrome automaticamente e preencherá o formulário para cada imóvel encontrado. O processo é totalmente automatizado.

---

## 📁 Estrutura do Projeto

```
zillow-google-forms-automation/
│
├── main.py             # Script principal
├── requirements.txt    # Dependências do projeto
├── README.md           # Documentação
├── .gitignore
│
└── images/
    └── project-demo.png
```

---

## 🔍 Como Funciona

```
1. requests.get()         →  Faz a requisição à página do Zillow Clone
2. BeautifulSoup          →  Extrai endereços, preços e links dos imóveis
3. Loop com Selenium      →  Para cada imóvel:
                               - Abre o Google Forms
                               - Preenche os 3 campos
                               - Clica em "Enviar"
4. Google Sheets          →  Dados disponíveis em planilha automaticamente
```

---

## 💡 Conceitos Praticados

- Web Scraping com `Requests` + `BeautifulSoup`
- Automação de navegador com `Selenium WebDriver`
- Manipulação e limpeza de dados HTML
- Integração entre sistemas (Scraper → Google Forms → Sheets)
- List comprehensions e walrus operator (`:=`) em Python

---

## 👨‍💻 Autor

**Danchristian Viecili**  
Bacharel em Ciência da Computação

[GitHub](https://github.com/Danchristian2004)  
[LinkedIn](https://www.linkedin.com/in/danchristian-viecili)