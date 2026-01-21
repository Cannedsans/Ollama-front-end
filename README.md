
# Ollama front-end

Uma simples interfaçe gráfica para utilizar um chat ollma, implementa um chat simples onde se pode enviar e receber mensagem com uma LLM local


## Stack utilizada

**Front-end:** Streamlit

**Conexão com IA:** ollama

**Linguagem:** python


## Testar localmente

Para conseguir utilizar o projeto já com as dependencias instaladas, é nescessário ter o ollama instalado na máquina hospedeira, além do modelo `qwen3` de 0.6 bilhão de parâmetros instalado:

```bash
    ollama pull qwen3:0.6b 
```