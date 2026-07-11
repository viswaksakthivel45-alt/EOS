#!/bin/bash
echo "=== Setting up Enterprise Gemma 4 Local Environment ==="

# Check if Ollama is installed
if ! command -v ollama &> /dev/null
then
    echo "Error: Ollama is not installed. Please download it from https://ollama.com"
    exit 1
fi

# Pull official base Gemma 4 model
echo "Pulling base Gemma 4 model..."
ollama pull gemma4:12b

# Create custom enterprise model from Modelfile
echo "Creating custom Enterprise Gemma 4 model..."
ollama create gemma4-enterprise -f ./Modelfile

echo "=== Setup Complete! Test with: ollama run gemma4-enterprise ==="