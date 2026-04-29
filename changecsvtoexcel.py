import pandas as pd 
import os 

def convert (input_folder, output_folder): 
     if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
     for filename in os.listdir(input_folder):
        if filename.endswith('.csv'):
            csv_file_path = os.path.join(input_folder, filename)
            excel_file_name = filename.replace('.csv', '.xlsx')
            excel_file_path = os.path.join(output_folder, excel_file_name)
            
            try:
                df = pd.read_csv(csv_file_path)
                df.to_excel(excel_file_path, index=False, engine='openpyxl')
                
                print(f"Converted '{csv_file_path}' to '{excel_file_path}'")
            except Exception as e:
                print(f"An error occurred while converting '{csv_file_path}': {e}")
         
    
input_folder = "/Users/Raghuwanshi/Desktop/Filterd output"
output_folder = "/Users/Raghuwanshi/Desktop/output_folder"
convert(input_folder, output_folder)