
# 📄 Invoice Parser

An intelligent **Invoice Parsing System** that extracts structured information from invoice documents such as invoice number, invoice date, vendor details, and total amount.

This project helps automate invoice data extraction and convert unstructured invoice documents into structured data that can be used in financial systems or analytics pipelines.

---

## 🚀 Features

- 📑 Automatic extraction of invoice information
- 🔍 Identifies key invoice fields including:
  - Invoice Number
  - Invoice Date
  - Vendor / Supplier
  - Buyer Details
  - Total Amount
- 📂 Converts invoice data into structured **JSON format**
- ⚡ Automates invoice processing workflows
- 🧩 Easily extendable for different invoice templates

---

## 🏗 Project Structure

```
invoice_parser/
│
├── data/                     # Sample invoice files
├── models/                   # Parsing / extraction models
├── config/                   # Configuration files
├── tests/                    # Unit tests
│
├── invoice_info.json         # Example parsed invoice output
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/ayushnp/invoice_parser.git
cd invoice_parser
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the invoice parser:

```bash
python main.py
```

Provide an invoice image or PDF as input and the system will extract structured information.

Example output:

```json
{
  "invoice_number": "INV-1024",
  "invoice_date": "2025-01-15",
  "vendor": "ABC Supplies Ltd.",
  "total_amount": "₹12,450"
}
```

---

## 🧪 Testing

Run the test suite using:

```bash
pytest
```

---

## 🛠 Technologies Used

- Python
- JSON
- OCR / Text Processing
- Data Parsing Techniques

---

## 📈 Future Improvements

- Support for multiple invoice formats
- Machine learning based document understanding
- Web interface for invoice upload
- Batch invoice processing
- Integration with accounting platforms

---

## 👨‍💻 Author

**Ayush N.P**

Computer Science Engineering Student  
Interested in **Data Science, Machine Learning, and Intelligent Automation**

GitHub: https://github.com/ayushnp

---

## 📜 License

This project is licensed under the **MIT License**.
