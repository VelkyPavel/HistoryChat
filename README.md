# HistoryChat
## History chat is an simple CLI python script to run ai models and load older chat sessions and continue in them, allowing to get an conversation for example from cloud model to local model
#### History Chat uses simple one turn chat, with no tools or agentic turns!
## How to setup:
1. Install the dependencies (recommended into venv python 3.12)
2. Modify the main.py file at the top variables to connect to your model (default is made for llama.cpp local server with port 8080)
## How to setup the history file:
The easiest way is to just upload this repository link or code + the example json history file to an ai like ChatGPT or Claude alongside the exported session json file from your provider (ex. Deepseek) and tell it transfer it. If your history contains sensitive data, then get also an other dump conversation and tell it to write an script so then locally you can convert it locally.
