# Projeto de validação de comunicação com API de IA

Este projeto foi feito em Python para validar a comunicação com a API da OpenAI.

## O que o projeto faz
- lê a chave da API pela variável de ambiente `OPENAI_API_KEY`
- envia uma pergunta para a API
- retorna o texto gerado pela IA
- trata erros comuns de autenticação, conexão e limite

## Estrutura
- `test_connection.py` -> script principal
- `requirements.txt` -> dependências
- `.env.exemplo` -> exemplo de variável de ambiente
- `.gitignore` -> evita subir segredo para o GitHub

## 1. Criar a chave da API
Crie sua chave no painel da OpenAI.
Nunca coloque a chave direto no código ou em repositório público.

## 2. Criar e ativar o ambiente virtual no Windows
```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

## 3. Instalar dependências
```powershell
pip install -r requirements.txt
```

## 4. Configurar a variável de ambiente no PowerShell
```powershell
$env:OPENAI_API_KEY="cole_sua_chave_aqui"
```

## 5. Executar o script
```powershell
python test_connection.py
```

## Exemplo de saída esperada
```text
Conexao com a API realizada com sucesso!

Pergunta enviada:
Explique em uma frase o que e uma API.

Resposta da IA:
Uma API e uma interface que permite que sistemas diferentes troquem dados e funcionalidades de forma padronizada.
```

## 6. Subir para o GitHub
```powershell
git init
git add .
git commit -m "Projeto de validacao da API de IA"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
git push -u origin main
```

Depois disso, copie o link público do repositório e entregue no trabalho.
