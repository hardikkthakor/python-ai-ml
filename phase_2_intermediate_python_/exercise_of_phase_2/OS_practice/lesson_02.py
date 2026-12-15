import os
folder_path = r"C:\Users\HARDIK\OneDrive\Desktop\Python With AI_ML\phase_2_intermediate_python_\exercise_of_phase_2\OS_practice\MyFiles"

# print("Current Working Location: ")
# print(os.getcwd())

# print("\nItems Inside MyFiles: ")
# print(os.listdir(folder_path))


# os.mkdir(os.path.join(folder_path, "Documents"))

# os.makedirs(os.path.join(folder_path, "Projects", "Python"), exist_ok= True)
# print("Folder Created!.")

file_path = os.path.join(folder_path, "Photo.png")
folder = os.path.join(folder_path, "Documents")

print("Does Photo.png exists?? ",os.path.exists(file_path))
print("Does Photo.png File??", os.path.isfile(file_path))
print("Is Document Folder??", os.path.isdir(folder))

