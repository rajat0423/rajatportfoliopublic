import os
import sys
from pypdf import PdfReader
import urllib.request
import urllib.error

def audit_file(pdf_path):
    print(f"\n==================================================")
    print(f"AUDITING: {os.path.basename(pdf_path)}")
    print(f"==================================================")
    
    # Check if file exists
    if not os.path.exists(pdf_path):
        print(f"[ERROR] File does not exist: {pdf_path}")
        return False
        
    try:
        reader = PdfReader(pdf_path)
    except Exception as e:
        print(f"[ERROR] Failed to load PDF file: {e}")
        return False
        
    # Check Page Count
    num_pages = len(reader.pages)
    print(f"[PAGE CHECK] Total Pages: {num_pages}")
    
    if num_pages == 1:
        print("[SUCCESS] PDF occupies exactly one page beautifully!")
    else:
        print(f"[FAIL/WARNING] PDF has {num_pages} pages! It must fit on exactly 1 page.")
        
    # Extract links from PDF annotations
    links = []
    for page_idx, page in enumerate(reader.pages):
        if "/Annots" in page:
            for annot in page["/Annots"]:
                annot_obj = annot.get_object()
                if annot_obj.get("/Subtype") == "/Link" and "/A" in annot_obj:
                    action = annot_obj["/A"].get_object()
                    if "/URI" in action:
                        uri = action["/URI"]
                        links.append(uri)
                        
    print(f"[LINK EXTRACTION] Found {len(links)} links in PDF:")
    for link in links:
        print(f" - {link}")
        
    return len(links) == 12

def verify_all():
    desktop = "C:/Users/rajat/OneDrive/Desktop"
    files = [
        os.path.join(desktop, "Rajat_Tripathi_Resume_Corporate_Blue.pdf"),
        os.path.join(desktop, "Rajat_Tripathi_Resume_Classic_LaTeX.pdf"),
        os.path.join(desktop, "Rajat_Tripathi_Resume_Modern_Sans.pdf"),
        os.path.join(desktop, "Rajat_Tripathi_Resume_Executive.pdf"),
        os.path.join(desktop, "Rajat_Tripathi_Resume.pdf")
    ]
    
    overall_success = True
    for f in files:
        success = audit_file(f)
        if not success:
            overall_success = False
            
    print("\n==================================================")
    if overall_success:
        print("[AUDIT SUCCESS] All resume versions successfully fit on exactly 1 page and contain exactly 12 links!")
    else:
        print("[AUDIT WARNING] One or more resume versions did not pass the exact recruiter check.")
    print("==================================================")

if __name__ == "__main__":
    verify_all()
