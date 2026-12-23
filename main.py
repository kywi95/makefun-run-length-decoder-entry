with open("/input/input.in", "rb") as f:
    data = f.read().strip()

out = []
i = 0
n = len(data)
while i < n:
    letter = data[i:i + 1]
    i += 1
    count = 0
    while i < n and 48 <= data[i] <= 57:
        count = count * 10 + data[i] - 48
        i += 1
    out.append(letter * count)

with open("/output/output.out", "wb") as f:
    f.write(b"".join(out))
