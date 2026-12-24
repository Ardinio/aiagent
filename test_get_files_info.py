from functions.get_files_info import get_files_info

def show(label, text):
    print(label)
    indent = "    " if text.startswith("Error:") else "  "
    for line in text.split("\n"):
        print(indent + line)

show("Result for current directory:", get_files_info("calculator", "."))

show("Result for 'pkg' directory:", get_files_info("calculator", "pkg"))

show("Result for '/bin' directory", get_files_info("calculator", "../"))

show("Result for '../' directory", get_files_info("calculator", "/bin"))
