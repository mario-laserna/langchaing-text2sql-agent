# 🤖 LangChain Text2SQL Agent (MCP Server)

Un agente inteligente construido con **LangChain** y **FastMCP** que convierte preguntas en lenguaje natural a consultas SQL, exponiendo sus capacidades como herramientas MCP (Model Context Protocol). Utiliza GPT-4o como modelo de lenguaje y SQLite como base de datos de ejemplo con datos de clientes.

## ✨ Funcionalidades

- **`listar_clientes`** — Obtiene todos los registros de la tabla de clientes directamente.
- **`consultar_negocio`** — Responde preguntas complejas en lenguaje natural usando Text2SQL (ej: *"¿Cuántos clientes recurrentes tenemos?"*).

## 🗂️ Estructura del proyecto

```
langchain-text2sql-agent/
├── main.py            # Servidor MCP con el agente LangChain
├── clientes.db        # Base de datos SQLite de ejemplo
├── pyproject.toml     # Dependencias del proyecto (uv)
├── uv.lock            # Lockfile de uv
├── .gitignore
├── Dockerfile
└── README.md
```

---

## 🚀 Instalación y ejecución local

### Requisitos previos

- Python 3.10 o superior
- [`uv`](https://docs.astral.sh/uv/) (gestor de paquetes recomendado)
- Una API Key de OpenAI

### 1. Clonar el repositorio

```bash
git clone https://github.com/mario-laserna/langchaing-text2sql-agent
cd langchain-text2sql-agent
```

### 2. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto con tu API Key de OpenAI:

```bash
cp .env.example .env  # si existe, o crea el archivo manualmente
```

Contenido del `.env`:

```env
OPENAI_API_KEY=sk-...tu-api-key-aqui...
```

### 3. Instalar dependencias

Con `uv` (recomendado):

```bash
uv sync
```

### 4. Ejecutar el servidor MCP

Para correr el servidor MCP
```bash
uv run python main.py
```

Para correr la web de pruebas del MCP
```bash
uv run fastmcp dev inspector main.py
```

El servidor quedará corriendo en `http://localhost:8090`.