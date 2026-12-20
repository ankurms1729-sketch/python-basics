# import os

# os.mkdir("PYTHON 100 DAY TARGET")

# for i in range(47, 101):
#     os.mkdir(f"PYTHON 100 DAY TARGET/Day {i}")


# import os

# folder=os.listdir("PYTHON 100 DAY TARGET")

# print(folder)

# for folders in folder:
#     print(folders)

import os

for i in range(47, 101):
    os.rename(
        f"PYTHON 100 DAY TARGET/Day {i}",
        f"PYTHON 100 DAY TARGET/hello {i}"
    )