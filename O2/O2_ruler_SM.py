
def ruler(left, right, height, rul=None):
    if rul is None:
        rul = [" "] * int(right)
    if height <= 0:
        return rul
    mid = (left + right) // 2
    ruler(left, mid, height-1, rul)
    rul[mid] = height
    print("-" * height)
    ruler(mid, right, height-1, rul)
    return rul



rul = ruler(0, 8, 3)
# for høyde n skal right være 2**n for en riktig output.
print(rul)