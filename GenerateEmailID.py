import pandas as pd



input_file = "C:/Users/Raghuwanshi/Desktop/Output of the LinkedIn Dumper/ScrappedData.txt"

with open(input_file, 'r') as file:
    content = file.read()
    print(content)
data = pd.read_csv(input_file, delimiter=';', encoding='utf-8')

# Generate the company email 
def generate_email(row):
    firstname = row['Firstname'].strip().capitalize()
    lastname = row['Lastname'].strip().capitalize()
    email = f"{firstname}.{lastname}@infineon.com"
    return email

# Extract the Names of Employee from the CSV file 
def new_csv_file_with_names_only(row):
    firstname = row['Firstname'].strip().capitalize()
    lastname = row['Lastname'].strip().capitalize()
    fullname = f"{firstname} {lastname} "
    return fullname

data['Email'] = data.apply(generate_email, axis=1)
data
output_file = '/Users/Raghuwanshi/Desktop/Output of the LinkedIn Dumper/output_with_emails.csv'
data.to_csv(output_file, index=False)

print(f"Data saved with email ID ")