#Create a program that reads a file and writes a modified version to a new file.

input_filename = input("Enter the input filename: ")
output_filename = input("Enter the output filename: ")

try:
    with open(input_filename, 'r') as input_file:
        content = input_filename.read()
        
        modified_content = content.upper()

        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)

            print(f"Successfully created modified file '{output_filename}'")
except FileNotFoundError:
      print("Error: The input file was not found.")
except Exception as e:
      print(f"An error ocured:{str(e)}")
