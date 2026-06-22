# Scraper de Notícias - Globo.com 🚀

Este é um projeto simples e eficiente em Python para extrair as principais notícias da página inicial do portal **Globo.com** e salvá-las diretamente em uma planilha Excel (`.xlsx`).

---

## 🛠️ Tecnologias Utilizadas

O projeto foi construído utilizando as seguintes bibliotecas Python:
* **[Requests](https://requests.readthedocs.io/)**: Para realizar requisições HTTP e obter o HTML da página.
* **[BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/)**: Para realizar o parsing e a extração dos dados do HTML (web scraping).
* **[Pandas](https://pandas.pydata.org/)**: Para manipulação dos dados extraídos e criação do DataFrame.
* **[Openpyxl](https://openpyxl.readthedocs.io/)**: Mecanismo para salvar os DataFrames do Pandas no formato Excel `.xlsx`.

---

## 📂 Estrutura do Projeto

* `globo_scraper.py`: Código-fonte principal que realiza a raspagem e salva o Excel.
* `requirements.txt`: Lista de dependências do projeto para fácil instalação.
* `.gitignore`: Arquivo para evitar o envio de arquivos desnecessários (como caches e planilhas geradas) para o repositório Git.

---

## ⚙️ Como Executar o Projeto Localmente

### 1. Clonar o repositório
```bash
git clone https://github.com/alexdistegit/Projeto-Globo-Noticias.git
cd Projeto-Globo-Noticias
```

### 2. Configurar o ambiente virtual (Recomendado)
```bash
# No Windows:
python -m venv venv
venv\Scripts\activate

# No Linux/macOS:
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 4. Executar o script
```bash
python globo_scraper.py
```

Após a execução, um arquivo chamado `noticias_globo.xlsx` será criado na pasta do projeto contendo as colunas **NOTÍCIAS** e **HIPERLINKS**.

---

## 📤 Instruções para Envio ao GitHub (`alexdistegit`)

Para enviar este projeto para o seu GitHub, execute os seguintes comandos no terminal:

1. **Inicializar o repositório Git local:**
   ```bash
   git init
   ```

2. **Adicionar os arquivos:**
   ```bash
   git add .
   ```

3. **Criar o primeiro commit:**
   ```bash
   git commit -m "feat: setup inicial do scraper de noticias da globo"
   ```

4. **Vincular ao seu repositório remoto no GitHub:**
   *(Crie um repositório vazio chamado `Projeto-Globo-Noticias` no seu perfil `alexdistegit` antes)*
   ```bash
   git branch -M main
   git remote add origin https://github.com/alexdistegit/Projeto-Globo-Noticias.git
   ```

5. **Enviar para o GitHub:**
   ```bash
   git push -u origin main
   ```

---

Desenvolvido por [alexdistegit](https://github.com/alexdistegit).
