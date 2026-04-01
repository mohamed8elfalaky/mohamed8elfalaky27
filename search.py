import argparse

parser = argparse.ArgumentParser(description="Simple grep tool")

parser.add_argument("search", help="string to search for")

parser.add_argument("files", nargs="+", help="files to search in")

parser.add_argument("-n", action="store_true", help="show line numbers")
parser.add_argument("-i", action="store_true", help="ignore case")
parser.add_argument("-v", action="store_true", help="invert match")
parser.add_argument("-x", action="store_true", help="exact match")

args = parser.parse_args()


search = args.search
files = args.files
n_flag = args.n
i_flag = args.i
v_flag = args.v
x_flag = args.x

for filename in files:
    try:
        with open(filename) as f:
            found = False

            for lineno, line in enumerate(f, 1):
                line_text = line.strip()

                search_text = search.lower() if i_flag else search
                line_check = line_text.lower() if i_flag else line_text

                match = line_check == search_text if x_flag else search_text in line_check

                if v_flag:
                    match = not match

                if match:
                    found = True
                    print(filename)
        if n_flag:
            output += str(lineno) + ":"

            output += line_text

        print(output)

        if not found:
                print(f"{filename}: not found")

    #except FileNotFoundError:
    # print(f"File not found: {filename}")