# llm-mvp-chat
Este é um exemplo de um MVP de chat usando Streamlit, que se comunica com uma API para enviar mensagens e receber respostas. Ele é projetado para ser simples e fácil de entender, servindo como um ponto de partida para construir um sistema de chat mais complexo.
Configure as variáveis de ambiente antes de iniciar o app:

```powershell
$env:API_URL="http://localhost:3000/chat"
$env:API_BEARER_TOKEN="sua_api_key"
```

Depois execute:

```powershell
streamlit run main.py
```
