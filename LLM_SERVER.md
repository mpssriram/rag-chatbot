# Starting the LLM server for Jarvis

Run these in PowerShell, one at a time.

## Start

Start the server (port 1234):

```powershell
lms server start
```

Load the chat model:

```powershell
lms load openai/gpt-oss-20b --context-length 8192 --yes
```

Load the embedding model:

```powershell
lms load text-embedding-embeddinggemma-300m-qat --yes
```

## Check

```powershell
lms server status
```

```powershell
lms ps
```

## Run Jarvis

```powershell
cd C:\python_practice\RAG_based-chatbot
```

```powershell
python main.py
```

## Stop (frees the GPU memory)

```powershell
lms unload --all
```

```powershell
lms server stop
```

## If something fails

- "Connection error" in Jarvis: the server is not started, or no model is loaded.
- "unable to allocate CUDA_Host buffer": not enough free RAM. Close PyCharm or Chrome and load again.
