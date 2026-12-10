elf = " gary the elf "
print(elf.strip().title())

candy_canes = 17
elves = 5
print(f"each elf gets {candy_canes//elves} candy canes, what's left over is {candy_canes%elves}")
print(2**10)

reindeer = ["dasher", "dancer", "prancer", "vixen"]
reindeer.append("rudolph")

print(reindeer[-1])
print(reindeer[0 : 3])
print(sorted(reindeer))
print(reindeer)
print(f"santa has {len(reindeer)} reindeer")

reindeer.remove("vixen")
print(reindeer)

snacks = ["cocoa", "cookies"]
backup_snacks = snacks[:] #assigned to value before appending fruitcake
gary_snacks = snacks #another name for the snacks value

snacks.append("fruitcake")
print(backup_snacks,gary_snacks)

snowman = {
    "name" : "frosty",
    "carrots" : 1
}

snowman["hat"] = "top hat"
snowman["carrots"] = 2

for k, v in snowman.items():
    print(f"key: {k}, value: {v}")

for k in snowman.keys():
    print(k)
for v in snowman.values():
    print(v)

print(snowman.get("scarf", "he is freezing"))

hat = snowman.pop("hat")
print(hat)

age = int(input("how old are you: "))
print(f"you were born in {2026-age}")