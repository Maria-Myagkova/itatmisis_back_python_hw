from pathlib import Path
def tree(directory, prefix = "", lvl = 0, mx_lvl = 2):
    if lvl > mx_lvl: return
    try:
        items = sorted (directory.iterdir(), key = lambda x:(x.is_file(), x.name.lower())) # если будет доступ
    except PermissionError: return
    for i, item in enumerate(items):
        posled = (i == len(items) - 1)
        if lvl == 0:
            print(f'{prefix}{item.name}')
        elif posled:
            connector = '└── '
            print(f'{prefix}{connector}{item.name}')
        else:
            connector = '├──'
            print(f'{prefix}{connector}{item.name}')
        if item.is_dir() and lvl < mx_lvl:
            new_pref = prefix + ('  ' if posled else "|  ")
            tree(directory, new_pref, lvl + 1, mx_lvl)
curr_dir = Path(".")
print(".")
tree(curr_dir)