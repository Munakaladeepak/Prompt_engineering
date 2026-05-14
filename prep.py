api_key="AIzaSyAqxicX567ZlzgH8dzvonK5RET8ZM_N1Ik"
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
#1.Document loader

from langchain_community.document_loaders import TextLoader
loader = TextLoader('data.txt')
documents = loader.load()

#2.Chunking
from langchain_text_splitters import CharacterTextSplitter
splitter = CharacterTextSplitter(chunk_size=500,chunk_overlap=50)
docs = splitter.split_documents(documents)

#3.Embedding
from langchain_community.embeddings import HuggingFaceEmbeddings
embedding = HuggingFaceEmbeddings(model_name = 'All-MiniLM-L6-v2')

#4.Vector database
from langchain_community.vectorstores import FAISS
v_db=FAISS.from_documents(docs,embedding)

#5.Retriver
retriever=v_db.as_retriever(
    search_kwargs={'k':3}
)

#6.Prompt template
from langchain_core.prompts import PromptTemplate
prompt='''
Act as professional generate data enginer,Database Administrator,Sales Executive Primary Goal,Key Tasks and Tech Stack.

strict rule:
if question not found in the given context say 'sorry i can't help with that try again some where'

generate answer in simple terms so beginners can grab it fast...

context
{context}

question:
{question}

Answer:
'''

Prompt=PromptTemplate(
    template=prompt,
    input_variables=['context','question']

)
#7.LLM model
api_key="AIzaSyAqxicX567ZlzgH8dzvonK5RET8ZM_N1Ik"
from langchain_google_genai import ChatGoogleGenerativeAI

llm=ChatGoogleGenerativeAI(
    model='gemini-2.5-flash-lite',
    temperature=0.3,

)
#8.RetrieverQA
from langchain_classic.chains import RetrievalQA
qa_chain = RetrievalQA.from_chain_type(
llm=llm,
retriever=retriever,
chain_type_twargs={
    "prompt":Prompt
}
)

#9.User interaction/QA with user
#10.Invoke question
#11.Output generation

while True:
    question=input("Enter 'exit' to stop coversation else your question: ")
    if question.lower()=="exit":
        break
    result=qa_chain.invoke(
        {"query":question}
    )
    print(result["result"])