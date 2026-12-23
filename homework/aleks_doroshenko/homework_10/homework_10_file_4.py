
PRICE_LIST = ('''тетрадь 50р
книга 200р
ручка 100р
карандаш 70р
альбом 120р
пенал 300р
рюкзак 500р''')

divide_text = PRICE_LIST.split('\n')

new_list = [x[:-1].split() for x in divide_text]
price_dict = {k: int(v) for k, v in new_list}

print(price_dict)
