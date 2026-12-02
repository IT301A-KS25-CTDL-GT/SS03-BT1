def reverse_code(code):
    if code == "":
        return ""
    return reverse_code(code[1:]) + code[0]


def is_symmetric(code):
    if len(code) <= 1:
        return True
    if code[0] != code[-1]:
        return False
    return is_symmetric(code[1:-1])


for code in ["MOMO24", "ABC", "X"]:
    print(f"Đảo {code}:", reverse_code(code))
for code in ["121", "7887", "12321", "MOMO", "A"]:
    print(f"{code} đối xứng?", is_symmetric(code))
print("Mã rỗng đối xứng?", is_symmetric(""))
