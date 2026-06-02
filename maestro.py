import csv
from docx import Document

def read_csv_data(csv_path):
    data = []
    with open(csv_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

def fill_template(template_path, output_path, data_row):
    doc = Document(template_path)
    for paragraph in doc.paragraphs:
        for key, value in data_row.items():
            placeholder = f"[{key}]"
            if placeholder in paragraph.text:
                paragraph.text = paragraph.text.replace(placeholder, value)
    doc.save(output_path)
    print(f"Generated: {output_path}")

def main():
    csv_file = "orders.csv"
    template_file = "template.docx"
    orders = read_csv_data(csv_file)
    for order in orders:
        output_file = f"order_{order['order_id']}.docx"
        fill_template(template_file, output_file, order)
    print("All documents generated successfully!")

if __name__ == "__main__":
    main()
