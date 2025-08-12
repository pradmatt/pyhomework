yas = int(input("Yaşınızı daxil edin: "))

if yas >= 18:
    vesike = input("Sürücülük vəsiqəniz varmı? (bəli/xeyr): ").lower()
    if vesike == "bəli":
        print("Maşın sürə bilərsən")
    else:
        print("Vəsiqə lazım")
else:
    print("Yaş çatmır")