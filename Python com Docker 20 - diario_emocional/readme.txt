# Diário Emocional com Análise de Sentimentos

## Como rodar o projeto com Docker

### Pré-requisitos:
- Docker instalado (https://www.docker.com/get-started)

### Instruções:

#### Windows, Linux e macOS:

1. Abra o terminal (ou PowerShell no Windows)
2. Navegue até a pasta do projeto (onde está o Dockerfile)
3. Execute os comandos abaixo:

```bash
docker build -t diario-emocional .
docker run -p 5000:5000 diario-emocional
