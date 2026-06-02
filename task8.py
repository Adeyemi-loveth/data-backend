## Read a CSV file using only Python's built-in csv module. Print column names, row count, first 5 rows
import csv
def csv_file(filename):
    row_count = 0
    first_five_rows = []
    column_names = []
    
    with open(filename, mode='r', newline='', encoding='utf-8') as file:
        csv_reader = csv.reader(file)

        try:
            column_names = next(csv_reader)
            row_count += 1
        except StopIteration:
            print(f"File {filename} is empty")
            return
        for index, row in enumerate(csv_reader):
            if index < 5:
                first_five_rows.append(row)
            row_count += 1

    print(f"Column names: {', '.join(column_names)}")
    print(f"Total row count: {row_count}")
    print("First 5 rows (data only):")
    for i, row in enumerate(first_five_rows):
        print(f"  Row {i+1}: {row}")

csv_file("students.csv")
