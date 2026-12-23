from re import findall

with open("/input/input.in", "rb") as f:
    data = f.read()

decoded = b"".join(letter * int(count) for letter, count in findall(rb"([a-z])([0-9]+)", data))

with open("/output/output.out", "wb") as f:
    f.write(decoded)



