import sys
import Quartz

def extract_text(pdf_path):
    pdf_url = Quartz.NSURL.fileURLWithPath_(pdf_path)
    pdf_doc = Quartz.PDFDocument.alloc().initWithURL_(pdf_url)
    
    if not pdf_doc:
        print("Failed to open PDF")
        return
        
    text = ""
    for i in range(pdf_doc.pageCount()):
        page = pdf_doc.pageAtIndex_(i)
        text += page.string() + "\n"
        
    print(text)

extract_text("DIOP Papa Doudou - Curriculum Vitae.pdf")
