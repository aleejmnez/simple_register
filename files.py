import csv
#funciont to save inventory to csv file, it takes the inventory list, the path to save and an optional parameter to include header
def save_csv(information, path, include_header=True):
    if not information:
        print("Cannot save: information is empty.")
        return

    try:#try catch error handling for file operations, it handles permission errors, IO errors and unexpected errors
        with open(path, mode='w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile, delimiter=',')
            if include_header:
                writer.writerow(['Name_students','Id','Age','Course','Status'])

            for students in information:
                name = students.get('Name_students', '').strip()
                id = students.get('Id', 0)
                age = students.get('Age', 0)
                course = students.get('Course', '')
                status = students.get('Status', '')
                writer.writerow([name, id, age, course, status])

        print(f"Inventory saved to: {path}") #path is the filename or path where the inventory was saved successfully
    except Exception as error:
        print(f"Unexpected error saving file '{path}': {error}") #catch any other unexpected error that may occur during the file writing process

def upload(information):
   invalid_rows=0
   csv_upload=[]
   try:
      with open(information,'r', encoding='utf-8') as csvfile:
         reader= csv.reader(csvfile)
         header= next(reader)
         if(header!=['Id', 'Name','Age','Program', 'State']):
            print("The header of the CSV file does not contain what was expected ")
         else:
            for students in information:
               if len(students)==5:
                   if not students[0] or not students[1] or not students[2] or not students[3] or not students[4]:
                      invalid_rows+=1
                   else:
                      try:
                         students=dict(zip(header, students))
                         students['Id']=int(students['Id'])
                         students['State']=bool(students['State'])
                         
                         csv_upload.append(students)
                      except ValueError: 
                         invalid_rows+=1
                         continue              
               else: invalid_rows+=1
            for i, fila in enumerate(reader, start=2):
               if len(fila)==5:
                   if not fila[0] or not fila[1] or not fila[2] or not fila[3] or not fila[4]:
                      invalid_rows+=1
                   else:
                      try:
                         students=dict(zip(header, fila))
                         students['Id']=int(students['Id'])
                         students['State']=bool(students['State'])
                         
                         csv_upload.append(students)
                      except ValueError: 
                         invalid_rows+=1
                         continue              
               else: invalid_rows+=1
      return csv_upload
   except FileNotFoundError:
      print("File not Found")