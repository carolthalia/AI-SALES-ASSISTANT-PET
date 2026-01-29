# AI-SALES-ASSISTANT-PET
como criar uma env: python -m venv env
como ativar uma env: source env/bin/activate
como desativar: deactivate

@app.post() é o melhor metodo para processamento e geração de conteudo 

@app.get() só le o q eu mando

pode ser usado de varias formas para tratar de erros de execução, para ter um retorno adequado:
try:
        pass
    except Exception as e: 
        raise HTTPException(status_code=500,detail=str(e))
