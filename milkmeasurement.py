with open("milkmeasurements.txt", "r") as f:
    file = f.read()
lines = file.split("\n")
entries = lines.pop(0)
bessie, elsie, mildred = 7, 7, 7
sorted_lines = []
changes = 0
for x in range(1, 101):
    for y in lines:
        if str(x) in y[:3]:
            sorted_lines.append(y)

for i in sorted_lines:
    j = i.split()
    for k in j:
        k = k.strip()
    
    if j[1] == "Bessie":
        if j[2][0] == "+":
            bessie += int(j[2][1])
            if bessie >= elsie or bessie >= mildred:
                changes += 1 
        else:
            bessie -= int(j[2][1])
            if (bessie <= elsie or bessie <= mildred) and (bessie + int(j[2][1]) >= elsie and bessie + int(j[2][1]) >= mildred):
                changes += 1     



    elif j[1] == "Elsie":
        if j[2][0] == "+":
            elsie += int(j[2][1])
            if elsie >= bessie or elsie >= mildred:
                changes += 1 
        else:
            elsie -= int(j[2][1])
            if (elsie <= bessie or elsie <= mildred) and (elsie + int(j[2][1]) >= bessie and elsie + int(j[2][1]) >= mildred):
                changes += 1    



    else:
        if j[2][0] == "+":
            mildred += int(j[2][1])
            if mildred >= elsie or mildred >= bessie:
                changes += 1 
        else:
            mildred -= int(j[2][1])
            if (mildred <= elsie or mildred <= bessie) and (mildred + int(j[2][1]) >= elsie and mildred + int(j[2][1]) >= bessie):
                changes += 1 
print(changes)