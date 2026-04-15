from PyPDF2 import PdfMerger

AllPDF =["CSE 2305_Lecture 01.pdf","NRF26-hackathon-rulebook.pdf"]

OurMarger= PdfMerger()

for newpdf in AllPDF:
    OurMarger.append(newpdf)

OurMarger.write("NewlyPdf.pdf")
OurMarger.close()