# Projeto Bronze — Ingestão de CSV (Guia do Zero)

Este projeto simula **um cenário real de Engenharia de Dados – Camada Bronze**.

O objetivo **não é modelar dados nem transformar**. Aqui você vai aprender a:

* preparar o ambiente corretamente
* isolar Python com venv
* usar variáveis de ambiente (.env)
* ingerir dados brutos (CSV)
* versionar tudo com Git

> 🔑 **Se você repetir este processo algumas vezes, você estará apto a trabalhar como Jr em projetos reais.**

---

## 📌 Visão Geral do Projeto

**Fonte de dados:** CSV público simples (dados fictícios de pacientes)

**Pipeline (simplificado):**

```
CSV bruto → Script Python → Camada Bronze (arquivo)
```

⚠️ Importante: **Bronze NÃO transforma dados.**
Ela apenas **recebe, valida minimamente e armazena dados crus**.

---

## 🧱 Estrutura Final do Projeto

```
empregadados-bronze/
│
├── data/
│   ├── raw/
│   │   └── patients.csv
│   └── bronze/
│       └── bronze_patients.csv
│
├── ingest_bronze_patients.py
├── read_csv_test.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 1️⃣ Clonando o Projeto

Abra o terminal **PowerShell** e execute:

```powershell
git clone https://github.com/SEU_USUARIO/empregadados-bronze.git
cd empregadados-bronze
```

Depois, abra no VS Code:

```powershell
code .
```

---

## 2️⃣ Criando e Ativando o Ambiente Virtual (venv)

### Criar venv

```powershell
python -m venv .venv
```

### Ativar venv

```powershell
.venv\Scripts\activate
```

Você deve ver algo assim no terminal:

```
(.venv) PS C:\...
```

### Verificar versão do Python

```powershell
python --version
```

Esperado:

```
Python 3.11.x
```

---

## 3️⃣ Instalando Dependências

Crie o arquivo `requirements.txt` com o conteúdo:

```
pandas
python-dotenv
psycopg2-binary
sqlalchemy
```

Instale:

```powershell
pip install -r requirements.txt
```

---

## 4️⃣ Criando o Arquivo .env

Crie um arquivo chamado `.env` na raiz do projeto:

```
DATA_DIR=data

DB_HOST=localhost
DB_NAME=empregadados
DB_USER=postgres
DB_PASS=123456
```

> ⚠️ Mesmo que o Postgres não seja usado agora, **isso simula um projeto real**.

---

## 5️⃣ Criando a Pasta de Dados

Crie a seguinte estrutura manualmente:

```
data/raw
data/bronze
```

---

## 6️⃣ Baixando o CSV (Fonte de Dados)

Use um CSV pequeno e público para treino.

Exemplo de conteúdo para `patients.csv`:

```csv
patient_id,name,gender,birth_date
1,Ana,F,1990-05-10
2,Carlos,M,1985-03-22
3,Marina,F,1998-11-02
```

Salve em:

```
data/raw/patients.csv
```

---

## 7️⃣ Script de Teste de Leitura (`read_csv_test.py`)

```python
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = os.getenv("DATA_DIR")
csv_path = os.path.join(DATA_DIR, "raw", "patients.csv")

print("Lendo arquivo:", csv_path)

df = pd.read_csv(csv_path)
print(df)
```

Execute:

```powershell
python read_csv_test.py
```

Se aparecer o dataframe → **ambiente OK**.

---

## 8️⃣ Script de Ingestão Bronze (`ingest_bronze_patients.py`)

```python
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = os.getenv("DATA_DIR")

raw_path = os.path.join(DATA_DIR, "raw", "patients.csv")
bronze_path = os.path.join(DATA_DIR, "bronze", "bronze_patients.csv")

# leitura do CSV bruto
df = pd.read_csv(raw_path)

print("✅ Arquivo carregado com sucesso")
print(f"📊 Total de linhas: {len(df)}")
print(f"📋 Colunas: {list(df.columns)}")

# salvando na camada bronze
df.to_csv(bronze_path, index=False)

print(f"🟫 Bronze salvo em: {bronze_path}")
```

Execute:

```powershell
python ingest_bronze_patients.py
```

---

## 9️⃣ O Que Você Aprendeu Aqui (Muito Importante)

✔ Criar ambiente isolado
✔ Usar variáveis de ambiente
✔ Separar dados brutos e bronze
✔ Criar ingestão reexecutável
✔ Simular pipeline real
✔ Versionar corretamente

👉 **Isso é Engenharia de Dados Jr real.**

---

## 🔜 Próximo Passo (Depois que dominar)

* Persistir Bronze no Postgres
* Criar camada Silver
* Validação de schema
* Tipagem de dados
* Logs

⚠️ **Não avance antes de refazer este projeto do zero sem olhar.**

---

🧠 Regra de Ouro:

> Se você entende Bronze, o resto é repetição.
