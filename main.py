from pypdf import PdfWriter

merger = PdfWriter()

Pdf = []

n = int(input("Enter number of pdfs you want to merge: \n"))

for i in range(0,n):
    name = input(f"Enter names of the pdf {i+1}: ")
    Pdf.append(name)

for pdf in Pdf:
    merger.append(pdf)

merger.write("Final.pdf")
merger.close()
