# Mini SIEM - Windows Event Analysis

## 📖 Sobre o Projeto

O Mini SIEM é uma aplicação desenvolvida em Python com Flask para análise simplificada de logs de segurança do Windows.

O sistema permite importar arquivos XML exportados do Windows Event Viewer, processar eventos de segurança, identificar eventos relevantes, classificar sua severidade e apresentar estatísticas em um dashboard web interativo.

Este projeto foi desenvolvido como atividade acadêmica da disciplina de Python aplicada à Segurança da Informação, com o objetivo de demonstrar conceitos fundamentais de programação voltados para análise de logs e monitoramento de eventos.

---

## 🎯 Objetivos

- Automatizar a análise de logs do Windows.
- Identificar eventos relevantes de segurança.
- Classificar eventos por nível de severidade.
- Gerar indicadores simples de risco.
- Apresentar informações através de uma interface web intuitiva.
- Aplicar conceitos de Python em um cenário real de Cyber Security.

---

## 🚀 Funcionalidades

### Importação de Logs

- Upload de arquivos XML exportados do Windows Event Viewer.

### Análise de Eventos

Detecção dos seguintes Event IDs:

| Event ID | Descrição | Severidade |
|-----------|------------|------------|
| 4624 | Logon bem-sucedido | INFO |
| 4625 | Falha de logon | MEDIUM |
| 4672 | Privilégios especiais atribuídos | MEDIUM |
| 4688 | Novo processo criado | HIGH |
| 4720 | Novo usuário criado | HIGH |
| 4728 | Usuário adicionado a grupo privilegiado | CRITICAL |
| 4732 | Usuário adicionado ao grupo Administradores | CRITICAL |

### Dashboard

- Total de eventos processados.
- Quantidade de eventos relevantes.
- Risk Score simplificado.
- Gráfico dos principais Event IDs.
- Tabela consolidada de eventos detectados.

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- Flask
- Plotly
- HTML5
- CSS3
- XML (Windows Event Logs)

---

## 📂 Estrutura do Projeto

```text
MiniSIEM/
│
├── app.py
├── uploads/
│
├── templates/
│   └── dashboard.html
│
├── static/
│
└── README.md
```

---

## ⚙️ Instalação

### Clone o repositório

```bash
git clone https://github.com/Knightleo01/minisiem.git

cd minisiem
```

### Crie um ambiente virtual (Opcional)

```bash
python -m venv venv
```

### Ative o ambiente

Windows:

```bash
venv\Scripts\activate
```

Linux:

```bash
source venv/bin/activate
```

### Instale as dependências

```bash
pip install flask plotly
```

---

## ▶️ Execução

Execute:

```bash
python app.py
```

ou

```bash
py app.py
```

Acesse:

```text
http://localhost:5000
```

---

## 📥 Como Exportar os Logs do Windows

1. Abra o **Visualizador de Eventos (Event Viewer)**.
2. Navegue até:

```text
Logs do Windows
└── Segurança
```

3. Clique em:

```text
Salvar Todos os Eventos Como...
```

4. Escolha o formato:

```text
XML
```

5. Faça upload do arquivo no sistema.

---

## 📊 Exemplo de Saída

### Resumo

```text
Total de Eventos: 24.512

Eventos Relevantes: 1.423

Risk Score: 100/100
```

### Eventos Detectados

| Severidade | Event ID | Quantidade |
|------------|----------|------------|
| INFO | 4624 | 721 |
| MEDIUM | 4672 | 702 |
| HIGH | 4688 | 15 |
| CRITICAL | 4720 | 2 |

Além disso, o sistema apresenta um gráfico interativo com os principais eventos encontrados.

---

## 🔒 Aplicação na Segurança da Informação

O projeto simula funcionalidades básicas encontradas em plataformas SIEM (Security Information and Event Management), permitindo:

- Centralização de eventos.
- Visibilidade sobre atividades do sistema.
- Identificação de comportamentos relevantes.
- Apoio inicial à análise de segurança.

---

## 📚 Conceitos de Python Utilizados

- Estruturas condicionais
- Estruturas de repetição
- Funções
- Dicionários
- Manipulação de arquivos
- Parsing XML
- Bibliotecas externas
- Desenvolvimento Web com Flask
- Visualização de dados

---

## 🎓 Contexto Acadêmico

Projeto desenvolvido para fins educacionais na disciplina de Python aplicada à Segurança da Informação.

O objetivo principal é demonstrar a utilização da linguagem Python em um cenário real de análise de logs e monitoramento de eventos de segurança.

---

## 📄 Licença

Este projeto é disponibilizado para fins acadêmicos e de aprendizado.
