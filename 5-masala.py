def find_phone(book, name):
    return book.get(name, "Topilmadi")

kitob = {
    'Ali': '998901234567',
    'Gulnoza': '998935678901'
}

print(find_phone(kitob, 'Ali'))
print(find_phone(kitob, 'Vali'))
