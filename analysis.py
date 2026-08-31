import pandas as pd
import matplotlib.pyplot as plt
import os

def print_statistics(df):
    total = len(df)
    selected = df['Selected'].sum()
    rejected = total - selected
    selection_pct = (selected / total) * 100 if total > 0 else 0
    avg_score = df['Final Score'].mean()
    highest_score = df['Final Score'].max()
    lowest_score = df['Final Score'].min()
    avg_cgpa = df['CGPA'].mean()
    avg_coding = df['Coding Score'].mean()
    avg_technical = df['Technical Test Score'].mean()

    print("\n===== Selection Statistics =====")
    print(f"Total students: {total}")
    print(f"Selected: {selected}")
    print(f"Rejected: {rejected}")
    print(f"Selection percentage: {selection_pct:.2f}%")
    print(f"Average Final Score: {avg_score:.2f}")
    print(f"Highest Final Score: {highest_score:.2f}")
    print(f"Lowest Final Score: {lowest_score:.2f}")
    print(f"Average CGPA: {avg_cgpa:.2f}")
    print(f"Average Coding Score: {avg_coding:.2f}")
    print(f"Average Technical Score: {avg_technical:.2f}")

    print("\n===== Top 10 Students by Final Score =====")
    top10 = df.head(10)[['Rank', 'Student ID', 'Student Name', 'Final Score', 'Status']]
    print(top10.to_string(index=False))

def generate_all_charts(df, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    plt.figure(figsize=(8,5))
    plt.hist(df['Final Score'], bins=15, color='skyblue', edgecolor='black')
    plt.title('Distribution of Final Scores')
    plt.xlabel('Final Score')
    plt.ylabel('Number of Students')
    plt.grid(axis='y', alpha=0.75)
    plt.savefig(os.path.join(output_dir, 'score_distribution.png'))
    plt.close()

    counts = df['Status'].value_counts()
    plt.figure(figsize=(6,6))
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=90,
            colors=['#66b3ff', '#ff9999'])
    plt.title('Selection Outcome')
    plt.savefig(os.path.join(output_dir, 'selection_counts.png'))
    plt.close()

    colors = df['Selected'].map({True: 'green', False: 'red'})
    plt.figure(figsize=(8,5))
    plt.scatter(df['CGPA'], df['Final Score'], c=colors, alpha=0.7)
    plt.title('CGPA vs Final Score')
    plt.xlabel('CGPA')
    plt.ylabel('Final Score')
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(output_dir, 'cgpa_vs_score.png'))
    plt.close()

    plt.figure(figsize=(8,5))
    plt.scatter(df['Coding Score'], df['Final Score'], c=colors, alpha=0.7)
    plt.title('Coding Score vs Final Score')
    plt.xlabel('Coding Score')
    plt.ylabel('Final Score')
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(output_dir, 'coding_vs_score.png'))
    plt.close()

    top10 = df.head(10)
    plt.figure(figsize=(10,6))
    bars = plt.barh(top10['Student Name'], top10['Final Score'], color='orange')
    plt.xlabel('Final Score')
    plt.title('Top 10 Students by Final Score')
    plt.gca().invert_yaxis()
    for bar, score in zip(bars, top10['Final Score']):
        plt.text(bar.get_width() - 5, bar.get_y() + bar.get_height()/2,
                 f'{score:.1f}', va='center')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'top10_students.png'))
    plt.close()

    print(f"\nCharts saved in '{output_dir}' directory.")
