from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

 
load_dotenv()
 
information = """Geoffrey Hinton is a British-Canadian computer
scientist, a pioneer of deep learning .Geoffrey Hinton (born December 6, 1947) is a British-Canadian computer scientist widely regarded as one of the founding fathers of modern artificial intelligence. Often called the “Godfather of AI,” he spent much of his career researching artificial neural networks—computer systems inspired by the way the human brain processes information. He earned his degree in experimental psychology from Cambridge University and his PhD in artificial intelligence from the University of Edinburgh in 1978. He later became a professor at the University of Toronto, where his research helped transform the field of machine learning.

Hinton's most important contributions include his work on backpropagation, a technique that allows artificial neural networks to learn from errors, and Boltzmann machines, which helped establish the foundations of deep learning. His research made it possible for computers to recognize patterns, interpret speech, identify objects in images, and perform increasingly sophisticated tasks. In 2018, he shared the prestigious ACM Turing Award with Yoshua Bengio and Yann LeCun for their groundbreaking contributions to deep learning. In 2024, Hinton received the Nobel Prize in Physics, alongside John Hopfield, for discoveries and inventions that enabled machine learning using artificial neural networks. 

In recent years, Hinton has become one of the most prominent voices warning about the potential dangers of artificial intelligence. After working at Google for approximately ten years, he resigned in 2023 so that he could speak more openly about AI's risks. He has expressed concerns about misinformation, job displacement, the possibility of machines becoming more intelligent than humans, and the difficulty of controlling increasingly powerful AI systems. His position is particularly interesting because he helped create the technology he now warns society to approach cautiously. Hinton believes AI could bring enormous benefits to humanity, but argues that researchers, governments, and technology companies must take its risks seriously and develop safeguards before its capabilities advance beyond our ability to control them
"""
 
summary_template = """Given the information {information}
about a person, I want you to create:
1. A short summary
2. Two interesting facts about them"""
 
prompt = PromptTemplate.from_template(summary_template)
llm = ChatOpenAI(model="gpt-4o-mini")
#llm = ChatOllama(model="qwen3:8b", temperature=0)

 
chain = prompt | llm
response = chain.invoke({"information": information})
print(response.content)
