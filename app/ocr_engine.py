# import pytesseract
# from PIL import Image
# import re

# def extract_aadhaar_info(image_path: str) -> dict:
#     try:
#         # Load image
#         img = Image.open(image_path)
        
#         # Extract text using Tesseract
#         # lang='eng+hin' can be used if Hindi pack is installed, sticking to eng for demo
#         text = pytesseract.image_to_string(img, lang='eng')
        
#         # Clean text for easier processing
#         lines = [line.strip() for line in text.split('\n') if line.strip()]
#         full_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "yob": None,
#             "address_snippet": None # Address is complex; we will capture context
#         }

#         # --- Regex Patterns ---
        
#         # 1. Aadhaar Number (XXXX XXXX XXXX)
#         aadhaar_pattern = r'\b\d{4}\s\d{4}\s\d{4}\b'
#         aadhaar_match = re.search(aadhaar_pattern, full_text)
#         if aadhaar_match:
#             data["aadhaar_number"] = aadhaar_match.group(0)

#         # 2. DOB (DD/MM/YYYY)
#         dob_pattern = r'DOB\s*:\s*(\d{2}/\d{2}/\d{4})|(\d{2}/\d{2}/\d{4})'
#         dob_match = re.search(dob_pattern, full_text, re.IGNORECASE)
#         if dob_match:
#             # Group 1 is with "DOB:", Group 2 is raw date
#             data["dob"] = dob_match.group(1) or dob_match.group(2)
        
#         # 3. Year of Birth (if DOB not found)
#         if not data["dob"]:
#             yob_pattern = r'Year of Birth\s*:\s*(\d{4})'
#             yob_match = re.search(yob_pattern, full_text, re.IGNORECASE)
#             if yob_match:
#                 data["yob"] = yob_match.group(1)

#         # 4. Gender
#         if re.search(r'\bMALE\b', full_text, re.IGNORECASE):
#             data["gender"] = "Male"
#         elif re.search(r'\bFEMALE\b', full_text, re.IGNORECASE):
#             data["gender"] = "Female"
#         elif re.search(r'\bTRANSGENDER\b', full_text, re.IGNORECASE):
#             data["gender"] = "Transgender"

#         # 5. Name Heuristic (Often the line before DOB or specific keywords)
#         # This is the hardest part. We look for English names near the top or near DOB.
#         # Strategy: Iterate lines, find the index of "DOB". The line above is often the name.
#         for i, line in enumerate(lines):
#             if "DOB" in line or "Year of Birth" in line:
#                 if i > 0:
#                     # Basic cleanup to remove "Govt of India" etc.
#                     potential_name = lines[i-1]
#                     if "Govt" not in potential_name and "India" not in potential_name:
#                         data["name"] = potential_name
#                 break
        
#         # 6. Address (Back of card logic usually, looking for "Address:")
#         address_match = re.search(r'Address\s*:\s*(.*?)(\d{6})', full_text, re.IGNORECASE | re.DOTALL)
#         if address_match:
#             data["address_snippet"] = f"{address_match.group(1)} {address_match.group(2)}".strip()

#         return data

#     except Exception as e:
#         return {"error": str(e)}
import site
import pytesseract
from PIL import Image
import re
import pdfplumber
from pdf2image import convert_from_path

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = file_path.split('.')[-1].lower()

#         if file_extension == 'pdf':
#             # Attempt 1: Direct Text Extraction (No spelling mistakes)
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             # Attempt 2: If no text found (scanned PDF), convert to images for OCR
#             if not full_text.strip():
#                 pages = convert_from_path(file_path)
#                 for page in pages:
#                     full_text += pytesseract.image_to_string(page, lang='eng')
# import pdfplumber
# from pdf2image import convert_from_path
# import pytesseract

# def extract_aadhaar_info(file_path: str, password: str = None) -> dict:
#     try:
#         full_text = ""
#         # ... (file extension logic)

#         if file_extension == 'pdf':
#             with pdfplumber.open(file_path, password=password) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             # If text extraction returns nothing, it might be a scanned image-based PDF
#             if not full_text.strip():
#                 # Note: poppler must be installed for this to work
#                 images = convert_from_path(file_path, user_pw=password)
#                 for img in images:
#                     full_text += pytesseract.image_to_string(img, lang='eng')
#         else:
#             # Standard Image Processing
#             img = Image.open(file_path)
#             full_text = pytesseract.image_to_string(img, lang='eng')
# import os
# import pdfplumber
# from pdf2image import convert_from_path
# import pytesseract
# from PIL import Image

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         # FIX: Extract the extension from the file_path string
#         file_extension = os.path.splitext(file_path)[1].lower().replace('.', '') [site: 1]

#         if file_extension == 'pdf':
#             # 1. Try Direct Text Extraction
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             # 2. Fallback to OCR if PDF is scanned
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     full_text += pytesseract.image_to_string(img, lang='eng')
#         else:
#             # 3. Handle standard images 
#             img = Image.open(file_path)
#             full_text = pytesseract.image_to_string(img, lang='eng')

#         # ... rest of your regex logic
#         # Processing the extracted text
#         lines = [line.strip() for line in full_text.split('\n') if line.strip()]
#         cleaned_full_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "address": None
#         }

#         # --- Enhanced Regex Patterns ---
        
#         # Aadhaar Number: Handles spaces or dashes
#         aadhaar_pattern = r'\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b'
#         aadhaar_match = re.search(aadhaar_pattern, cleaned_full_text)
#         if aadhaar_match:
#             data["aadhaar_number"] = aadhaar_match.group(0)

#         # DOB/YOB: Handles multiple formats
#         dob_pattern = r'(?:DOB|Year of Birth|Birth)\s*[:\s]*(\d{2}/\d{2}/\d{4}|\d{4})'
#         dob_match = re.search(dob_pattern, cleaned_full_text, re.IGNORECASE)
#         if dob_match:
#             data["dob"] = dob_match.group(1)

#         # Gender: Specific word boundary checks
#         if re.search(r'\b(MALE|MALE|Male)\b', cleaned_full_text):
#             data["gender"] = "Male"
#         elif re.search(r'\b(FEMALE|FEMALE|Female)\b', cleaned_full_text):
#             data["gender"] = "Female"

#         # Name: Improved Heuristic
#         # Usually occurs before the DOB line or after "Government of India"
#         for i, line in enumerate(lines):
#             if any(x in line for x in ["DOB", "Year of Birth", "Birth"]):
#                 if i > 0:
#                     data["name"] = lines[i-1]
#                 break

#         return data

#     except Exception as e:
#         return {"error": str(e)}
# import pytesseract
# from PIL import Image
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower().replace('.', '')

#         # --- STEP 1: Text Extraction Layer ---
#         if file_extension == 'pdf':
#             with pdfplumber.open(file_path) as pdf:
#                 # Extract text from all pages
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             # If PDF is scanned (no digital text), convert to image for OCR
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     full_text += pytesseract.image_to_string(img, lang='eng')
#         else:
#             # Handle standard images
#             img = Image.open(file_path)
#             full_text = pytesseract.image_to_string(img, lang='eng')

#         # Clean up text
#         lines = [line.strip() for line in full_text.split('\n') if line.strip()]
#         combined_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "address": None
#         }

#         # --- STEP 2: Logic for Data (Regex) ---
        
#         # 1. Aadhaar Number (Handles spaces or no spaces)
#         aadhaar_pattern = r'\b\d{4}\s?\d{4}\s?\d{4}\b'
#         aadhaar_match = re.search(aadhaar_pattern, combined_text)
#         if aadhaar_match:
#             data["aadhaar_number"] = aadhaar_match.group(0)

#         # 2. DOB (DD/MM/YYYY)
#         dob_pattern = r'(\d{2}/\d{2}/\d{4})'
#         dob_match = re.search(dob_pattern, combined_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # 3. Gender
#         if re.search(r'\bMALE\b', combined_text, re.IGNORECASE):
#             data["gender"] = "Male"
#         elif re.search(r'\bFEMALE\b', combined_text, re.IGNORECASE):
#             data["gender"] = "Female"

#         # 4. Name (Improved Logic to avoid the Slice Error)
#         # We look for the line before 'DOB' or 'Year of Birth'
#         for index in range(len(lines)):
#             current_line = lines[index]
#             if "DOB" in current_line or "Year of Birth" in current_line or "Birth" in current_line:
#                 if index > 0:
#                     potential_name = lines[index-1]
#                     # Filter out common headers to ensure accuracy
#                     if "GOVERNMENT" not in potential_name.upper() and "INDIA" not in potential_name.upper():
#                         data["name"] = potential_name
#                 break

#         return data

#     except Exception as e:
#         return {"error": str(e)}

# import pytesseract
# from PIL import Image
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# def extract_aadhaar_info(image_path: str) -> dict:
#     try:
#         full_text = ""
#         # 1. Properly identify file extension
#         file_extension = os.path.splitext(image_path)[1].lower()

#         # 2. Extract Text based on file type
#         if file_extension == ".pdf":
#             with pdfplumber.open(image_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             # If digital extraction failed (scanned PDF), use OCR
#             if not full_text.strip():
#                 images = convert_from_path(image_path)
#                 for img in images:
#                     full_text += pytesseract.image_to_string(img, lang='eng')
#         else:
#             # Standard image handling
#             img = Image.open(image_path)
#             full_text = pytesseract.image_to_string(img, lang='eng')

#         # 3. Clean and split lines
#         lines = [line.strip() for line in full_text.split('\n') if line.strip()]
#         combined_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "address_snippet": None
#         }

#         # --- Regex Patterns ---
        
#         # Aadhaar Number
#         aadhaar_pattern = r'\b\d{4}\s\d{4}\s\d{4}\b'
#         aadhaar_match = re.search(aadhaar_pattern, combined_text)
#         if aadhaar_match:
#             data["aadhaar_number"] = aadhaar_match.group(0)

#         # DOB (DD/MM/YYYY)
#         dob_pattern = r'(\d{2}/\d{2}/\d{4})'
#         dob_match = re.search(dob_pattern, combined_text)
#         if dob_match:
#             data["dob"] = dob_match.group(1)

#         # Gender
#         if re.search(r'\bMALE\b', combined_text, re.IGNORECASE):
#             data["gender"] = "Male"
#         elif re.search(r'\bFEMALE\b', combined_text, re.IGNORECASE):
#             data["gender"] = "Female"

#         # 4. Name Heuristic (Fixed Integer Indexing)
#         # We use a standard range-based loop to ensure 'i' is always an integer
#         for i in range(len(lines)):
#             line = lines[i]
#             if "DOB" in line or "Year of Birth" in line or "Birth" in line:
#                 if i > 0:
#                     potential_name = lines[i-1]
#                     # Avoid capturing headers as names
#                     if "GOVERNMENT" not in potential_name.upper() and "INDIA" not in potential_name.upper():
#                         data["name"] = potential_name
#                 break
        
#         # Address Snippet
#         address_match = re.search(r'Address\s*:\s*(.*?)(\d{6})', combined_text, re.IGNORECASE)
#         if address_match:
#             data["address_snippet"] = f"{address_match.group(1)} {address_match.group(2)}".strip()

#         return data

#     except Exception as e:
#         # This will now catch and return the actual error string if something else fails
#         return {"error": str(e)}

# import pytesseract
# from PIL import Image
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 # Fallback for scanned PDFs
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     full_text += pytesseract.image_to_string(img, lang='eng')
#         else:
#             img = Image.open(file_path)
#             full_text = pytesseract.image_to_string(img, lang='eng')

#         # Clean text: keep stars/X's for masked numbers
#         lines = [line.strip() for line in full_text.split('\n') if line.strip()]
#         combined_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "address": None
#         }

        # --- Enhanced Regex Patterns ---
        
        # 1. Masked/Unmasked Aadhaar Number
        # Matches: 1234 5678 9012 OR XXXX XXXX 1234 OR **** **** 1234
    #     mask_pattern = r'\b([xX\*]{4}\s[xX\*]{4}\s\d{4}|\d{4}\s\d{4}\s\d{4})\b'
    #     aadhaar_match = re.search(mask_pattern, combined_text)
    #     if aadhaar_match:
    #         # Force all mask characters to '*' for consistency
    #         data["aadhaar_number"] = aadhaar_match.group(0).replace('x', '*').replace('X', '*')

    #     # 2. DOB (DD/MM/YYYY)
    #     dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', combined_text)
    #     if dob_match:
    #         data["dob"] = dob_match.group(0)

    #     # 3. Gender
    #     if re.search(r'\b(MALE|Male)\b', combined_text):
    #         data["gender"] = "Male"
    #     elif re.search(r'\b(FEMALE|Female)\b', combined_text):
    #         data["gender"] = "Female"

    #     # 4. Name Heuristic (Safely handles index)
    #     for i in range(len(lines)):
    #         line_upper = lines[i].upper()
    #         if "DOB" in line_upper or "YEAR OF BIRTH" in line_upper:
    #             if i > 0:
    #                 # Capture the line above DOB as the name
    #                 potential_name = lines[i-1]
    #                 # Exclude common institutional text
    #                 if "GOVERNMENT" not in potential_name.upper() and "INDIA" not in potential_name.upper():
    #                     data["name"] = potential_name
    #             break

    #     return data

    # except Exception as e:
    #     return {"error": str(e)}
    #     aadhaar_regex = r'\b([xX\*0-9]{4}\s[xX\*0-9]{4}\s\d{4})\b'
        
    #     aadhaar_match = re.search(aadhaar_regex, full_text)
    #     if aadhaar_match:
    #         # Clean the output to ensure consistency (replacing X with *)
    #         raw_number = aadhaar_match.group(0)
    #         data["aadhaar_number"] = raw_number.replace('x', '*').replace('X', '*')
        
    #     # --- Other Details ---
    #     # DOB
    #     dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', full_text)
    #     if dob_match:
    #         data["dob"] = dob_match.group(0)

    #     # Gender 
    #     if re.search(r'\b(MALE|Male)\b', full_text):
    #         data["gender"] = "Male"
    #     elif re.search(r'\b(FEMALE|Female)\b', full_text):
    #         data["gender"] = "Female"

    #     # Name Heuristic (Safely handles index to avoid slice errors) 
    #     for i in range(len(lines)):
    #         if any(key in lines[i].upper() for key in ["DOB", "YEAR OF BIRTH"]):
    #             if i > 0:
    #                 potential_name = lines[i-1]
    #                 if "GOVERNMENT" not in potential_name.upper() and "INDIA" not in potential_name.upper():
    #                     data["name"] = potential_name
    #             break

    #     return data

    # except Exception as e:
    #     return {"error": str(e)}
# import pytesseract
# from PIL import Image
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     full_text += pytesseract.image_to_string(img, lang='eng')
#         else:
#             img = Image.open(file_path)
#             full_text = pytesseract.image_to_string(img, lang='eng')

#         # 2. String Normalization
#         # Replace common OCR errors for masked characters with 'X'
#         normalized_text = full_text.replace('×', 'X').replace('*', 'X').replace('.', 'X')
#         # Clean up lines for Name heuristic
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         # Collapse all spaces for Aadhaar matching
#         flat_text = re.sub(r'\s+', ' ', " ".join(lines))

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "address": None
#         }

#         # --- STEP 3: Flexible Masked Aadhaar Regex ---
#         # Matches 4-4-4 format where first two blocks can be digits or X/x
#         # Patterns: XXXX XXXX 1234, 1234 5678 9012, xxxx xxxx 1234
#         aadhaar_pattern = r'\b([xX\d]{4})[\s-]?([xX\d]{4})[\s-]?(\d{4})\b'
        
#         match = re.search(aadhaar_pattern, flat_text)
#         if match:
#             # part1 = match.group(1).upper().replace('X', '*')
#             # part2 = match.group(2).upper().replace('X', '*')
#             # part3 = match.group(3) 
#             # data["aadhaar_number"] = f"{part1} {part2} {part3}"
#             part1 = match.group(1).replace('x', '*').replace('X', '*')
#             part2 = match.group(2).replace('x', '*').replace('X', '*')
#             part3 = match.group(3) # This remains as numbers
#             data["aadhaar_number"] = f"{part1} {part2} {part3}"
#         # --- STEP 4: Other Details ---
#         # DOB
#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # Gender
#         if re.search(r'\b(MALE|Male)\b', flat_text):
#             data["gender"] = "Male"
#         elif re.search(r'\b(FEMALE|Female)\b', flat_text):
#             data["gender"] = "Female"

#         # Name Heuristic (Safely handles index to avoid slice errors)
#         for i in range(len(lines)):
#             line_upper = lines[i].upper()
#             if "DOB" in line_upper or "YEAR OF BIRTH" in line_upper:
#                 if i > 0:
#                     potential_name = lines[i-1]
#                     if "GOVERNMENT" not in potential_name.upper() and "INDIA" not in potential_name.upper():
#                         data["name"] = potential_name
#                 break

#         return data

#     except Exception as e:
#         return {"error": str(e)}

# import easyocr
# import numpy as np
# from PIL import Image
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# # Initialize the EasyOCR Reader (English)
# # This stays outside the function so it doesn't reload every time
# reader = easyocr.Reader(['en'])

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer (PDF vs Image)
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             # If no digital text, convert PDF pages to images for EasyOCR
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     # EasyOCR works best with numpy arrays or file paths
#                     results = reader.readtext(np.array(img), detail=0)
#                     full_text += " ".join(results) + "\n"
#         else:
#             # Standard image handling with EasyOCR
#             results = reader.readtext(file_path, detail=0)
#             full_text = " ".join(results)

#         # 2. String Normalization
#         # Clean text and replace common misreads of mask symbols
#         normalized_text = full_text.replace('×', 'X').replace('*', 'X').replace('.', 'X')
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         flat_text = re.sub(r'\s+', ' ', " ".join(lines))

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "dob": None,
#             "address_snippet": None
#         }

#         # --- 3. Masked Aadhaar Logic ---
#         # Matches 12-character patterns with spaces (XXXX XXXX 1234)
#         aadhaar_pattern = r'\b([xX\d]{4})\s([xX\d]{4})\s(\d{4})\b'
        
#         match = re.search(aadhaar_pattern, flat_text)
#         if match:
#             # Force output to: **** **** 1234
#             data["aadhaar_number"] = f"**** **** {match.group(3)}"
        
#         # --- 4. Other Details ---
#         # DOB (DD/MM/YYYY)
#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # Gender
#         if re.search(r'\b(MALE|Male)\b', flat_text):
#             data["gender"] = "Male"
#         elif re.search(r'\b(FEMALE|Female)\b', flat_text):
#             data["gender"] = "Female"

#         # Name Heuristic (Safely uses integer indices)
#         for i in range(len(lines)):
#             line_upper = lines[i].upper()
#             if any(key in line_upper for key in ["DOB", "YEAR OF BIRTH"]):
#                 if i > 0:
#                     potential_name = lines[i-1]
#                     if "GOVERNMENT" not in potential_name.upper() and "INDIA" not in potential_name.upper():
#                         data["name"] = potential_name
#                 break

#         return data

#     except Exception as e:
#         return {"error": str(e)}

# import easyocr
# import numpy as np
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# # Initialize EasyOCR outside to avoid reload delays
# reader = easyocr.Reader(['en'])

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     results = reader.readtext(np.array(img), detail=0)
#                     full_text += " ".join(results) + "\n"
#         else:
#             results = reader.readtext(file_path, detail=0)
#             full_text = " ".join(results)

#         # 2. Text Normalization
#         normalized_text = full_text.replace('×', 'X').replace('*', 'X').replace('.', 'X')
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         flat_text = re.sub(r'\s+', ' ', " ".join(lines))

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "vid": None,
#             "dob": None,
#             "mobile": None
#         }

#         # --- 3. Aadhaar Number (12 digits) ---
#         # Look for 4-4-4 pattern that isn't part of a 16-digit VID
#         aadhaar_pattern = r'\b([xX\d]{4})\s([xX\d]{4})\s(\d{4})\b'
#         aadhaar_match = re.search(aadhaar_pattern, flat_text)
#         if aadhaar_match:
#             data["aadhaar_number"] = f"**** **** {aadhaar_match.group(3)}"

#         # --- 4. VID Number (16 digits) ---
#         vid_pattern = r'\bVID\s*[:\s]*(\d{4}\s\d{4}\s\d{4}\s\d{4})\b'
#         vid_match = re.search(vid_pattern, flat_text, re.IGNORECASE)
#         if vid_match:
#             data["vid"] = vid_match.group(1)

#         # --- 5. Mobile Number (10 digits) ---
#         # Often labeled as "Mobile" or found near the end of the text
#         mobile_pattern = r'\b(?:Mobile|Phone|Mo)\s*[:\s]*(\d{10})\b'
#         mobile_match = re.search(mobile_pattern, flat_text, re.IGNORECASE)
#         if mobile_match:
#             data["mobile"] = mobile_match.group(1)

#         # --- 6. Name and DOB Logic ---
#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # Improved Name Heuristic
#         # Search for names in lines above the DOB or Gender
#         for i in range(len(lines)):
#             line_upper = lines[i].upper()
#             if any(key in line_upper for key in ["DOB", "YEAR OF BIRTH", "GENDER", "MALE", "FEMALE"]):
#                 # Usually, the name is 1 or 2 lines above the DOB
#                 # We check up to 3 lines back to find a valid non-header string
#                 for j in range(1, 4):
#                     if i - j >= 0:
#                         potential_name = lines[i-j]
#                         # Clean out noise
#                         if not any(x in potential_name.upper() for x in ["GOVT", "INDIA", "TO", "UNIQUE", "AUTHORITY"]):
#                             data["name"] = potential_name
#                             break
#                 if data["name"]: break

#         # Gender
#         if re.search(r'\b(MALE|Male)\b', flat_text):
#             data["gender"] = "Male"
#         elif re.search(r'\b(FEMALE|Female)\b', flat_text):
#             data["gender"] = "Female"

#         return data

#     except Exception as e:
#         return {"error": str(e)}


# import easyocr
# import numpy as np
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# # Initialize EasyOCR
# reader = easyocr.Reader(['en'])

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     results = reader.readtext(np.array(img), detail=0)
#                     full_text += "\n".join(results) + "\n"
#         else:
#             results = reader.readtext(file_path, detail=0)
#             full_text = "\n".join(results)

#         # 2. Pre-processing
#         normalized_text = full_text.replace('×', 'X').replace('*', 'X')
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         flat_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "vid": None,
#             "dob": None,
#             "mobile": None
#         }

#         # --- 3. VID Number (16 Digits) ---
#         # We extract this first so we can remove it from consideration for Aadhaar
#         vid_match = re.search(r'\b(\d{4}\s\d{4}\s\d{4}\s\d{4})\b', flat_text)
#         if vid_match:
#             data["vid"] = vid_match.group(1)

#         # --- 4. Aadhaar Number (12 Digits) ---
#         # This regex ensures we ONLY pick 12 digits, and NOT 12 digits that are part of a 16-digit VID
#         aadhaar_pattern = r'\b([xX\d]{4}\s[xX\d]{4}\s\d{4})\b'
#         aadhaar_matches = re.findall(aadhaar_pattern, flat_text)
        
#         for match in aadhaar_matches:
#             # If this match is just a subset of the VID we already found, skip it
#             if data["vid"] and match.replace(" ", "") in data["vid"].replace(" ", ""):
#                 continue
#             data["aadhaar_number"] = f"**** **** {match[-4:]}"
#             break

#         # --- 5. Mobile & DOB ---
#         mobile_match = re.search(r'\b([6-9]\d{9})\b', flat_text)
#         if mobile_match:
#             data["mobile"] = mobile_match.group(1)

#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # --- 6. Name Extraction (High Precision) ---
#         # Logic: Find the line containing "Male/Female/DOB". 
#         # The line immediately above that is usually the name.
#         for i in range(len(lines)):
#             current_line = lines[i].upper()
#             if any(x in current_line for x in ["MALE", "FEMALE", "DOB", "YEAR OF"]):
#                 # Look at the 2 lines above the Gender/DOB line
#                 for offset in [1, 2]:
#                     if i - offset >= 0:
#                         candidate = lines[i - offset]
#                         # Cleanup candidate: must be mostly letters, no "Government" or "India"
#                         if len(re.findall(r'[A-Za-z]', candidate)) > 3:
#                             if not any(word in candidate.upper() for word in ["GOVT", "INDIA", "HELP", "ENROL", "UNIQUE"]):
#                                 data["name"] = candidate
#                                 break
#                 if data["name"]: break

#         # --- 7. Gender ---
#         if "FEMALE" in flat_text.upper():
#             data["gender"] = "Female"
#         elif "MALE" in flat_text.upper():
#             data["gender"] = "Male"

#         return data

#     except Exception as e:
#         return {"error": str(e)}

# import easyocr
# import numpy as np
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# # Initialize EasyOCR
# reader = easyocr.Reader(['en'])

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     results = reader.readtext(np.array(img), detail=0)
#                     full_text += "\n".join(results) + "\n"
#         else:
#             results = reader.readtext(file_path, detail=0)
#             full_text = "\n".join(results)

#         # 2. Pre-processing
#         normalized_text = full_text.replace('×', 'X').replace('*', 'X')
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         flat_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "vid": None,
#             "dob": None,
#             "mobile": None,
#             "address": None
#         }

#         # --- 3. VID & Aadhaar Logic ---
#         vid_match = re.search(r'\b(\d{4}\s\d{4}\s\d{4}\s\d{4})\b', flat_text)
#         if vid_match:
#             data["vid"] = vid_match.group(1)

#         aadhaar_pattern = r'\b([xX\d]{4}\s[xX\d]{4}\s\d{4})\b'
#         aadhaar_matches = re.findall(aadhaar_pattern, flat_text)
#         for match in aadhaar_matches:
#             if data["vid"] and match.replace(" ", "") in data["vid"].replace(" ", ""):
#                 continue
#             data["aadhaar_number"] = f"**** **** {match[-4:]}"
#             break

#         # --- 4. Mobile & DOB ---
#         mobile_match = re.search(r'\b([6-9]\d{9})\b', flat_text)
#         if mobile_match:
#             data["mobile"] = mobile_match.group(1)

#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # --- 5. Address Extraction ---
#         # Look for text starting with "Address" and ending with a 6-digit Pincode
#         # This handles multi-line addresses effectively
#         address_pattern = r'Address\s*:\s*(.*?)\s*(\d{6})'
#         address_match = re.search(address_pattern, flat_text, re.IGNORECASE)
#         if address_match:
#             data["address"] = f"{address_match.group(1).strip()} {address_match.group(2)}"

#         # --- 6. Name Extraction ---
#         for i in range(len(lines)):
#             current_line = lines[i].upper()
#             if any(x in current_line for x in ["MALE", "FEMALE", "DOB", "YEAR OF"]):
#                 for offset in [1, 2, 3]: # Look back up to 3 lines
#                     if i - offset >= 0:
#                         candidate = lines[i - offset]
#                         if len(re.findall(r'[A-Za-z]', candidate)) > 3:
#                             if not any(word in candidate.upper() for word in ["GOVT", "INDIA", "HELP", "UNIQUE", "ADDRESS"]):
#                                 data["name"] = candidate
#                                 break
#                 if data["name"]: break

#         # --- 7. Gender ---
#         if "FEMALE" in flat_text.upper():
#             data["gender"] = "Female"
#         elif "MALE" in flat_text.upper():
#             data["gender"] = "Male"

#         return data

#     except Exception as e:
#         return {"error": str(e)}


# import easyocr
# import numpy as np
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# # Initialize EasyOCR
# reader = easyocr.Reader(['en'])

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     results = reader.readtext(np.array(img), detail=0)
#                     full_text += "\n".join(results) + "\n"
#         else:
#             results = reader.readtext(file_path, detail=0)
#             full_text = "\n".join(results)

#         # 2. Pre-processing
#         # We don't replace '*' globally anymore because we need to detect existing masks
#         normalized_text = full_text.replace('×', 'X') 
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         flat_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "vid": None,
#             "dob": None,
#             "mobile": None,
#             "address": None
#         }

#         # --- 3. VID Extraction ---
#         vid_match = re.search(r'\b(\d{4}\s\d{4}\s\d{4}\s\d{4})\b', flat_text)
#         if vid_match:
#             data["vid"] = vid_match.group(1)

#         # --- 4. Custom Aadhaar Logic (Masked vs Full) ---
#         # Matches 12-char pattern: XXXX XXXX 1234 or 1234 5678 9012
#         aadhaar_pattern = r'\b([xX\*0-9]{4}\s[xX\*0-9]{4}\s\d{4})\b'
#         aadhaar_matches = re.findall(aadhaar_pattern, flat_text)
        
#         for match in aadhaar_matches:
#             # Skip if this is just the VID
#             if data["vid"] and match.replace(" ", "") in data["vid"].replace(" ", ""):
#                 continue
            
#             # Check if the first 8 characters contain X or *
#             prefix = match[:9] # Includes the first two blocks and a space
#             if any(char in prefix for char in ['x', 'X', '*']):
#                 # It is masked: Return as **** **** 1234
#                 last_four = match[-4:]
#                 data["aadhaar_number"] = f"**** **** {last_four}"
#             else:
#                 # It is NOT masked: Return full number as is
#                 data["aadhaar_number"] = match
#             break

#         # --- 5. Mobile & DOB ---
#         mobile_match = re.search(r'\b([6-9]\d{9})\b', flat_text)
#         if mobile_match:
#             data["mobile"] = mobile_match.group(1)

#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match:
#             data["dob"] = dob_match.group(0)

#         # --- 6. Address Extraction ---
#         address_pattern = r'Address\s*:\s*(.*?)\s*(\d{6})'
#         address_match = re.search(address_pattern, flat_text, re.IGNORECASE)
#         if address_match:
#             data["address"] = f"{address_match.group(1).strip()} {address_match.group(2)}"

#         # --- 7. Improved Name Extraction ---
#         for i in range(len(lines)):
#             current_line = lines[i].upper()
#             # Name is usually above Gender or DOB
#             if any(x in current_line for x in ["MALE", "FEMALE", "DOB", "YEAR OF"]):
#                 # Scan up to 4 lines above for a valid name
#                 for offset in range(1, 5):
#                     if i - offset >= 0:
#                         candidate = lines[i - offset]
#                         # Must contain letters, not be a known header
#                         if len(re.findall(r'[A-Za-z]', candidate)) > 3:
#                             if not any(word in candidate.upper() for word in ["GOVT", "INDIA", "UNIQUE", "ADDRESS", "AUTHORITY"]):
#                                 data["name"] = candidate
#                                 break
#                 if data["name"]: break

#         # --- 8. Gender ---
#         if "FEMALE" in flat_text.upper():
#             data["gender"] = "Female"
#         elif "MALE" in flat_text.upper():
#             data["gender"] = "Male"

#         return data

#     except Exception as e:
#         return {"error": str(e)}

import easyocr
import numpy as np
import re
import os
import pdfplumber
from pdf2image import convert_from_path

# Initialize EasyOCR
reader = easyocr.Reader(['en'])

def extract_aadhaar_info(file_path: str) -> dict:
    try:
        full_text = ""
        file_extension = os.path.splitext(file_path)[1].lower()

        # 1. Extraction Layer
        if file_extension == ".pdf":
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        full_text += page_text + "\n"
            
            if not full_text.strip():
                images = convert_from_path(file_path)
                for img in images:
                    results = reader.readtext(np.array(img), detail=0)
                    full_text += "\n".join(results) + "\n"
        else:
            results = reader.readtext(file_path, detail=0)
            full_text = "\n".join(results)

        # 2. Pre-processing
        # Keep '*' and 'X' for mask detection
        normalized_text = full_text.replace('×', 'X').replace('|', '')
        lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
        flat_text = " ".join(lines)

        data = {
            "name": None,
            "gender": None,
            "aadhaar_number": None,
            "vid": None,
            "dob": None,
            "mobile": None,
            "address": None
        }

        # --- 3. VID Extraction (16 Digits) ---
        vid_match = re.search(r'\b(\d{4}\s?\d{4}\s?\d{4}\s?\d{4})\b', flat_text)
        if vid_match:
            data["vid"] = vid_match.group(1)

        # --- 4. Robust Aadhaar Logic ---
        # Matches 12 chars with optional spaces: XXXX XXXX 1234 or XXXXXXXXXXXX
        # Regex: Look for 12 chars (X, *, or digits) that aren't part of the 16-digit VID
        aadhaar_pattern = r'\b([xX\*0-9]{4}\s?[xX\*0-9]{4}\s?\d{4})\b'
        aadhaar_matches = re.findall(aadhaar_pattern, flat_text)
        
        for match in aadhaar_matches:
            clean_match = match.replace(" ", "")
            # Skip if match is inside the VID string
            if data["vid"] and clean_match in data["vid"].replace(" ", ""):
                continue
            
            # Check for masking
            if any(char in clean_match[:8] for char in ['x', 'X', '*']):
                data["aadhaar_number"] = f"**** **** {clean_match[-4:]}"
            else:
                # Return full number with standard 4-4-4 spacing
                data["aadhaar_number"] = f"{clean_match[:4]} {clean_match[4:8]} {clean_match[8:]}"
            break

        # --- 5. Mobile & DOB ---
        mobile_match = re.search(r'\b([6-9]\d{9})\b', flat_text)
        if mobile_match:
            data["mobile"] = mobile_match.group(1)

        dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
        if dob_match:
            data["dob"] = dob_match.group(0)

        # --- 6. Address Extraction (Bilingual Support) ---
        # Look for "Address" or the Hindi "पता"
        address_pattern = r'(?:Address|पता)\s*[:\s]*(.*?)\s*(\d{6})'
        address_match = re.search(address_pattern, flat_text, re.IGNORECASE)
        if address_match:
            data["address"] = f"{address_match.group(1).strip()} {address_match.group(2)}"

        # --- 7. Improved Name Extraction ---
        for i in range(len(lines)):
            line_upper = lines[i].upper()
            if any(x in line_upper for x in ["MALE", "FEMALE", "DOB", "YEAR OF"]):
                # Scan up to 4 lines back
                for offset in range(1, 5):
                    if i - offset >= 0:
                        candidate = lines[i - offset]
                        # Must have significant alphabetic content
                        if len(re.findall(r'[A-Za-z]', candidate)) > 5:
                            if not any(word in candidate.upper() for word in ["GOVT", "INDIA", "UNIQUE", "ADDRESS", "AUTHORITY", "FATHER"]):
                                data["name"] = candidate
                                break
                if data["name"]: break
        print(address_pattern)
        print(address_match)

        # --- 8. Gender ---
        if "FEMALE" in flat_text.upper():
            data["gender"] = "Female"
        elif "MALE" in flat_text.upper():
            data["gender"] = "Male"

        return data

    except Exception as e:
        return {"error": str(e)}

# import easyocr
# import numpy as np
# import re
# import os
# import pdfplumber
# from pdf2image import convert_from_path

# # Initialize EasyOCR
# reader = easyocr.Reader(['en'])

# def extract_aadhaar_info(file_path: str) -> dict:
#     try:
#         full_text = ""
#         file_extension = os.path.splitext(file_path)[1].lower()

#         # 1. Extraction Layer
#         if file_extension == ".pdf":
#             with pdfplumber.open(file_path) as pdf:
#                 for page in pdf.pages:
#                     page_text = page.extract_text()
#                     if page_text:
#                         full_text += page_text + "\n"
            
#             if not full_text.strip():
#                 images = convert_from_path(file_path)
#                 for img in images:
#                     results = reader.readtext(np.array(img), detail=0)
#                     full_text += "\n".join(results) + "\n"
#         else:
#             results = reader.readtext(file_path, detail=0)
#             full_text = "\n".join(results)

#         # 2. String Normalization (CRITICAL for Masked Numbers)
#         # Replace common OCR misreads of masks (dots, small x, etc.) with a standard X
#         normalized_text = full_text.replace('×', 'X').replace('x', 'X').replace('.', 'X').replace('*', 'X')
#         lines = [line.strip() for line in normalized_text.split('\n') if line.strip()]
#         flat_text = " ".join(lines)

#         data = {
#             "name": None,
#             "gender": None,
#             "aadhaar_number": None,
#             "vid": None,
#             "dob": None,
#             "mobile": None,
#             "address": None
#         }

#         # --- 3. VID Extraction ---
#         vid_match = re.search(r'\b(\d{4}\s?\d{4}\s?\d{4}\s?\d{4})\b', flat_text)
#         if vid_match:
#             data["vid"] = vid_match.group(1)

#         # --- 4. Robust Aadhaar Logic ---
#         # Look for 12 characters that are either X or digits, with optional spaces
#         # We allow for any character that might look like a mask in the first 8 positions
#         aadhaar_pattern = r'\b([X\d]{4}\s?[X\d]{4}\s?\d{4})\b'
#         aadhaar_matches = re.findall(aadhaar_pattern, flat_text)
        
#         for match in aadhaar_matches:
#             clean_match = match.replace(" ", "")
            
#             # Skip if match is actually the VID
#             if data["vid"] and clean_match in data["vid"].replace(" ", ""):
#                 continue
            
#             # CHECK MASKING: If it contains 'X' or if it's 12 digits but we want to check for masking
#             if 'X' in clean_match[:8]:
#                 # It is masked: Force your requested format
#                 data["aadhaar_number"] = f"**** **** {clean_match[-4:]}"
#             else:
#                 # It is a full number: Format as 1234 5678 9012
#                 data["aadhaar_number"] = f"{clean_match[:4]} {clean_match[4:8]} {clean_match[8:]}"
#             break

#         # --- 5. Mobile & DOB & Gender ---
#         mobile_match = re.search(r'\b([6-9]\d{9})\b', flat_text)
#         if mobile_match: data["mobile"] = mobile_match.group(1)

#         dob_match = re.search(r'(\d{2}/\d{2}/\d{4})', flat_text)
#         if dob_match: data["dob"] = dob_match.group(0)

#         if "FEMALE" in flat_text.upper(): data["gender"] = "Female"
#         elif "MALE" in flat_text.upper(): data["gender"] = "Male"

#         # --- 6. Address Extraction ---
#         address_pattern = r'(?:Address|पता)\s*[:\s]*(.*?)\s*(\d{6})'
#         address_match = re.search(address_pattern, flat_text, re.IGNORECASE)
#         if address_match:
#             data["address"] = f"{address_match.group(1).strip()} {address_match.group(2)}"

#         # --- 7. Name Extraction (Highest Priority) ---
#         for i in range(len(lines)):
#             line_upper = lines[i].upper()
#             if any(x in line_upper for x in ["MALE", "FEMALE", "DOB", "YEAR OF"]):
#                 for offset in range(1, 5):
#                     if i - offset >= 0:
#                         candidate = lines[i - offset]
#                         # Name must have letters and not be a header
#                         if len(re.findall(r'[A-Za-z]', candidate)) > 5:
#                             if not any(w in candidate.upper() for w in ["GOVT", "INDIA", "UNIQUE", "ADDRESS", "FATHER"]):
#                                 data["name"] = candidate
#                                 break
#                 if data["name"]: break

#         return data

#     except Exception as e:
#         return {"error": str(e)}