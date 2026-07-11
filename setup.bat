@echo off
echo === Setting up Enterprise Gemma 4 Local Environment ===

where ollama >nul 2>nul
if %errorlevel% neq 0 (
    echo Error: Ollama is not installed. Download it from https://ollama.com
    exit /b 1
)

echo Pulling base Gemma 4 model...
ollama pull gemma4:12b

echo Creating custom Enterprise Gemma 4 model...
ollama create gemma4-enterprise -f Modelfile

echo === Setup Complete! Test with: ollama run gemma4-enterprise ===