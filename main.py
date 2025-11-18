import pymupdf

def main():
    # Open the PDF file
    doc = pymupdf.open("minutes.pdf")

    # Iterate through each page and extract text
    for page_number in range(3):
        page = doc.load_page(page_number)
        text = page.get_text()
        print(f"--- Page {page_number + 1} ---")
        print(text)
        print("\n")

    # Close the document
    doc.close()

if __name__ == "__main__":
    main()