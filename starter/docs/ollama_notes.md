# Ollama Notes

## Basic commands

The command ollama run llama3.2:1b starts an interactive chat with a model. The command ollama list shows the installed models and their sizes. The command ollama ps shows which model is loaded in memory and how large its context is.

## Context window

On computers with less than 24 GiB of video memory Ollama uses a default context window of 4096 tokens. The value can be changed for one session with the command /set parameter num_ctx 8192. A larger context window needs more memory, which is a problem on the 4 GB lab machines.

## Quantization

Models downloaded with ollama pull are quantized. The usual format is Q4_K_M, which stores weights with about 4 bits. A Q8_0 model uses about 8 bits per weight and is roughly twice as large as the Q4_K_M version of the same model.
