import PyPDF2

def extract_text_pypdf2(pdf):
    text = ""  
    reader = PyPDF2.PdfReader(pdf)
        
        # Iterate through each page and extract text
    for page_num in range(len(reader.pages)):
         page = reader.pages[page_num]
         text += page.extract_text()
            
    return text

