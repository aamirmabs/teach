# E1: clean a typed name. Replace each ____ so the check values pass.
# Check values: "  asha khan " gives Asha Khan
#               "BEN o'neil" gives Ben O'Neil
def format_name(raw_name):
    return raw_name.____().____()


print(format_name("  asha khan "))
print(format_name("BEN o'neil"))
