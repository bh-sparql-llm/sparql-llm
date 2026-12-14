import fastembed

    
if __name__ == "__main__":
    print("Hello, World!")	
    import onnxruntime as ort
    #ort.set_default_logger_severity(1)  
    
    from fastembed import TextEmbedding

    embedding_model = TextEmbedding(
        model_name="BAAI/bge-small-en-v1.5", 
        providers=["CPUExecutionProvider","CUDAExecutionProvider"],
        
    )
    
    documents = [
        "I love machine learning",
        "I hate machine learning",
    ]
    import timeit
    #list(embedding_model.embed(documents))
    print(timeit.timeit(lambda: list(embedding_model.embed(documents)), number=10))