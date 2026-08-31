import selection
import analysis
import os

def main():
    data_dir = "data"
    output_dir = "output"
    input_file = os.path.join(data_dir, "students.csv")
    output_file = os.path.join(output_dir, "selected_students.csv")

    df_raw = selection.load_data(input_file)
    df_clean, dropped_info = selection.clean_data(df_raw)
    selection.print_cleaning_summary(dropped_info)
    df_clean = selection.check_eligibility(df_clean)
    df_clean = selection.calculate_scores(df_clean)
    df_clean = selection.make_selection(df_clean)
    df_clean = selection.rank_students(df_clean)
    selection.save_selected(df_clean, output_file)
    analysis.print_statistics(df_clean)
    analysis.generate_all_charts(df_clean, output_dir)

    print("\nProcess completed successfully.")

if __name__ == "__main__":
    main()
