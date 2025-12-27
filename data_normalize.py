import os
import pandas as pd


class Normalizer:
    def __init__(self, input_dir, output_dir):
        self.input_dir = input_dir
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)


    def normalize_files(self):

        for file in os.listdir(self.input_dir):
            input_path = os.path.join(self.input_dir, file)
            name, ext = os.path.splitext(file)
            output_path = os.path.join(self.output_dir, f"{name}.parquet")

            if ext.lower() == ".csv":
                df = pd.read_csv(input_path)

            elif ext.lower() == ".json":
                try:
                    df = pd.read_json(input_path)

                except ValueError:
                    df = pd.read_json(input_path, lines=True)
            
            else:
                print(f"Formato de arquivo não suportado: {file}")
                continue

            for col in df.columns:
                if df[col].apply(lambda x: isinstance(x, (list, dict))).any():
                    df[col] = df[col].astype(str)

            df = df.drop_duplicates().reset_index(drop=True)
            df.to_parquet(output_path, index=False)
            print(f"Arquivo salvo: {output_path}")

if __name__ == "__main__":
    normalized_data = Normalizer(input_dir="bronze", output_dir="silver")
    normalized_data.normalize_files()