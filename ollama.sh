#!/bin/bash

docker run -td -v $PWD/_ollama:/root/.ollama --name ollama ollama/ollama:0.11.4

host=`docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' ollama`

echo "Ollama 的监听地址为 $host:11434"
