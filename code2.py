import pandas as pd
import matplotlib.pyplot as plt

EXCEL_PATH = 'data.xlsx'

df = pd.read_excel(EXCEL_PATH)

label_col = df.columns[0]
alg_cols = df.columns[1:]

x_labels = df[label_col].astype(str).tolist()
x_pos = range(len(x_labels))

plt.figure(figsize=(9, 5))
bar_width = 0.8 / len(alg_cols)
for i, col in enumerate(alg_cols):
    positions = [p + i * bar_width for p in x_pos]
    plt.bar(positions, df[col], width=bar_width, label=col)
plt.xticks([p + bar_width * (len(alg_cols) - 1) / 2 for p in x_pos], x_labels)
plt.xlabel(label_col)
plt.ylabel('Run time')
plt.title('Bar Chart - Run Time per Algorithm')
plt.legend()
plt.tight_layout()
plt.savefig('bar_chart.png', dpi=150)
plt.close()

plt.figure(figsize=(9, 5))
for col in alg_cols:
    plt.plot(x_labels, df[col], marker='o', label=col)
plt.xlabel(label_col)
plt.ylabel('Run time')
plt.title('Line Chart - Run Time per Algorithm')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('line_chart.png', dpi=150)
plt.close()

plt.figure(figsize=(7, 5))
plt.boxplot([df[col] for col in alg_cols], labels=alg_cols)
plt.ylabel('Run time')
plt.title('Box Plot - Run Time Distribution per Algorithm')
plt.tight_layout()
plt.savefig('box_plot.png', dpi=150)
plt.close()

alg2_col = [c for c in alg_cols if 'Alg.2' in str(c) or 'Alg2' in str(c)][0]
alg2_mean = df[alg2_col].mean()

print(f"Rows read from excel: {len(df)}")
print(f"Columns: {list(df.columns)}")
print(f"Average run time for {alg2_col}: {alg2_mean:.2f}")
print("Charts saved: bar_chart.png, line_chart.png, box_plot.png")
