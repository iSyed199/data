import os
from pathlib import Path
from absl import app


def main(_):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(script_dir, "input_files")
    staged_dir = os.path.join(script_dir, "staged_data")
    Path(staged_dir).mkdir(parents=True, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.endswith(".csv") and "ALL_AREAS" in filename:
            input_file_path = os.path.join(input_dir, filename)
            staged_file_path = os.path.join(staged_dir, filename)

            with open(input_file_path, 'r', encoding='latin-1') as f_in, \
                 open(staged_file_path, 'w', encoding='latin-1') as f_out:
                for line in f_in:
                    if '02063' in line[:15] or '02066' in line[:15]:
                        continue
                    f_out.write(line)


if __name__ == "__main__":
    app.run(main)
