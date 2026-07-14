## First we will load the document 
## then divide it into chunks 
from langchain_community.document_loaders import  RecursiveUrlLoader , WebBaseLoader
import streamlit as st
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate 
from langchain_core.messages import AIMessage , HumanMessage , SystemMessage
from langchain_core.output_parsers import StrOutputParser
from  langchain_core.runnables import RunnableParallel , RunnablePassthrough , RunnableLambda ,RunnableSequence
from dotenv import load_dotenv
import os


load_dotenv()
@st.cache_resource
def load_embedding_models() :

        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        return embeddings
embeddings = load_embedding_models()
print("embeding model being loaded")
llm = ChatGoogleGenerativeAI(
            model="gemini-flash-latest",
            temperature=0
        )

print("model_loaded")

st.set_page_config(page_title="Website Assistant", page_icon="🌐")

st.title("🌐 Website Assistant")

# ---------------- Session State ----------------

if "chain" not in st.session_state:
    st.session_state.chain = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content="You are a helpful AI assistant with expertise in plants.")
    ]
print(" session created")

# ---------------- URL ----------------

url = st.text_input("Enter Website URL")

# ---------------- Load Website ----------------

if st.button("Load Website"):

    with st.spinner("Loading Website..."):

        

       

        all_chunks = []
        if os.path.exists("vector_store_Web_assistant/index.faiss"):
            vector_store = FAISS.load_local(
                "vector_store_Web_assistant",
                 embeddings,
                allow_dangerous_deserialization=True
            )
        
        else :
            loader = WebBaseLoader(
            web_path =url,
            
        )

            text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
            for document in loader.lazy_load():
              chunks = text_splitter.split_documents([document])
              all_chunks.extend(chunks)

            vector_store = FAISS.from_documents(
             all_chunks,
            embeddings
        )
            vector_store.save_local("vector_store_Web_assistant")
            print("chunks_created")
            print(len(all_chunks))
    
        retriever = vector_store.as_retriever()

        
        prompt = ChatPromptTemplate.from_messages([
            (
                "human",
                """
Context:
{context}

Question:
{question}
"""
            )
        ])
        print("prompt_created")
        def history(prompt_value):
            return st.session_state.chat_history + prompt_value.messages

        add_history = RunnableLambda(history)

        retriever_chain = RunnableParallel(
            context=retriever,
            question=RunnablePassthrough()
        )
        print("parallel chain created ")
        chain = (
            retriever_chain
            | prompt
            | add_history
            | llm
            | StrOutputParser()
        )

        st.session_state.chain = chain

    st.success("Website Loaded Successfully!")
    
# ---------------- Show Previous Chat ----------------

for message in st.session_state.chat_history:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# ---------------- Chat ----------------

if st.session_state.chain is not None:

    query = st.chat_input("Ask a Question")

    if query:

        with st.chat_message("user"):
            st.write(query)

        result = st.session_state.chain.invoke(query)
        print("query invoked")
        with st.chat_message("assistant"):
            st.write(result)

        st.session_state.chat_history.append(
            HumanMessage(content=query)
        )

        st.session_state.chat_history.append(
            AIMessage(content=result)
        )