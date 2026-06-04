import ollama

response = ollama.list()

#print(response)

# chat example
res = ollama.chat(
    model="llama3.1",
    messages=[
        {"role":"user", "content":"What is the capital of France?"},
    ]
)

#print(res["message"]["content"])

res2 = ollama.chat(
    model="llama3.1",
    messages=[
        {"role":"user", "content":"Why is the ocean so salty?"},
        ],
        stream=True,
)

#for chunk in res2:
  #  print(chunk["message"]["content"], end="", flush=True)


# The Ollama Python Library's API is designed around the Ollama

# Generate Example

res3 = ollama.generate(
    model="llama3.1",
    prompt="why iis the sky blue?",
)

# show
#print(ollama.show("llama3.1"))


# Create a new model with modelfile
ollama.create(
    model="knowitall",
    from_="llama3.1", 
    system="You are Bilge, a very smart assistant who knows everything about ocean and answers questions succintly and informatively.", # 'system' ersetzt 'SYSTEM'
    parameters={     
        "temperature": 0.1
    }
)

res4 = ollama.generate(
    model="knowitall",
    prompt="why is the ocean salty?",
)

print(res4)

# delete models
ollama.delete("knowitall")