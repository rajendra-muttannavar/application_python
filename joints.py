a={1, 2}
b={1, 2, 3, 4}
print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint({7, 8}))
print(b.isdisjoint({4, 9}))