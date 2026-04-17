from langchain_community import document_loaders

loader=document_loaders.PyPDFLoader(r"C:\Users\Chinmay C Bhat\Downloads\Books\Books\c-sharp-features-succinctly.pdf")
docs=loader.load()
print(docs)