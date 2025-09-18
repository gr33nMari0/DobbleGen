from itertools import combinations

array = ["a", "b", "c", "d", "e", "f", "g"]

permutations = []

for i in range(len(array)):
  for j in range(len(array)):
    for k in range(len(array)):
      if (not( (array[i] == array[j]) or (array[i] == array[k]) or (array[j] == array[k]))):
        permutations.append(array[i] + array[j] + array[k])
        
print(permutations)
print(len(permutations))




array = ["a", "b", "c", "d", "e", "f", "g"]

# choose 3
combinations_list = ["".join(c) for c in combinations(array, 3)]

print(combinations_list)
print(len(combinations_list))