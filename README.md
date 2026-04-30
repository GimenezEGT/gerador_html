# 🧬 Gerador de HTML - Páginas de Produto

Uma aplicação web interna desenvolvida com **Streamlit** para automatizar e padronizar a criação de códigos HTML para o site da empresa. 

Esta ferramenta foi criada para permitir que equipes sem conhecimento técnico em programação ou marcação Web possam gerar as páginas de lançamento de novos produtos em lote, transformando planilhas do Excel diretamente em blocos de código prontos para publicação.

---

## ✨ Funcionalidades

* **Processamento em Lote (Batch):** Converte dezenas de linhas de uma planilha Excel (`.xlsx`) em um único documento de texto com todos os blocos HTML estruturados.
* **Duas Rotas Especializadas:**
  * **Kits Padrão:** Agrupa múltiplas apresentações e reagentes sob o mesmo produto principal.
  * **Kits PCR:** Processa informações linha a linha com características fixas de biologia molecular.
* **Validação Inteligente:** Verifica automaticamente se a planilha enviada possui todas as colunas obrigatórias antes de rodar, retornando avisos amigáveis em caso de erro.
* **Interface Visual:** Um ambiente web simples onde o usuário apenas seleciona opções, faz o upload e baixa o resultado final.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.8+**
* **Streamlit** (Interface Web)
* **Pandas** (Manipulação de dados estruturados)
* **OpenPyXL** (Leitura de arquivos nativos do Excel)

---

## 📥 Como Instalar e Executar (Localmente)

Se você precisa rodar a aplicação na sua própria máquina para testes ou desenvolvimento, siga os passos abaixo:

1. **Clone o repositório ou baixe a pasta do projeto.**
2. **Abra o terminal na pasta do projeto.**
3. **Instale as dependências** executando o comando:
   ```bash
   pip install -r requirements.txt
   ```
4. **Inicie a aplicação Streamlit:**
   ```bash
   streamlit run app.py
   ```
5. O aplicativo será aberto automaticamente no seu navegador padrão (geralmente no endereço `http://localhost:8501`).

---

## 📋 Estrutura Esperada das Planilhas

Para que o gerador funcione corretamente, os arquivos `.xlsx` de entrada devem conter colunas específicas na primeira linha (cabeçalho). A ordem das colunas não importa, mas a nomenclatura deve ser exata:

### 🧪 1. Kits Padrão
* `produto`, `finalidade`, `metodo`, `armazenamento`, `tipo_amostra`, `comprimento_onda`, `sensibilidade`, `linearidade`, `numero_testes`, `apresentacao`, `reagentes`.
* *Nota: Para separar múltiplos reagentes na mesma célula, utilize ponto e vírgula (`;`).*

### 🧬 2. Kits PCR
* `nome_kit`, `finalidade`, `numero_testes`, `apresentacao`, `reagentes`, `armazenagem`, `transporte`, `tipos_amostras`, `faixa_deteccao`, `volume_total`, `volume_dna`.
* *Nota: Para separar múltiplos reagentes na mesma célula, utilize ponto e vírgula (`;`).*

---

## 🚀 Como Usar a Ferramenta

1. Acesse o link da aplicação (ou rode localmente).
2. No menu principal, selecione o **Tipo de Arquivo** (Kits Padrão ou Kits PCR).
3. Clique em **Browse files** e faça o upload da sua planilha `.xlsx`.
4. Aguarde a mensagem de sucesso (geralmente leva menos de 1 segundo).
5. Clique no botão **"📥 Baixar Arquivo .txt Completo"** ou copie o código diretamente da área de prévia.

---

## 👨‍💻 Autor e Manutenção

Desenvolvido por **Enrico Gimenez**.
Para dúvidas, reportar bugs ou solicitar novas rotas de automação para diferentes famílias de produtos, abra uma *Issue* neste repositório ou entre em contato diretamente.
