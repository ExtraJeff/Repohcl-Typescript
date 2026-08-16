import csv
input_file = 'Typedoc.csv'
output_file = 'Typedoc_rounded.csv'

with open(input_file, 'r', newline='', encoding='utf-8') as infile:
    reader = csv.reader(infile)
    rows = list(reader)

for i in range(1, len(rows)):
    if len(rows[i]) >= 5:
        try:
            score = float(rows[i][4])
            rows[i][4] = f"{score:.2f}"
        except ValueError:
            pass

with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    writer = csv.writer(outfile)
    writer.writerows(rows)

print(f"处理完成！结果已保存到 {output_file}")