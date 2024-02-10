def user_name_valid(list_of_users):
    while True:
        signal = False
        user_name = input("Molimo Vas unesite korisnicko ime, ili -1 za odustajanje\n")
        if user_name == "-1":
            return -1

        for line in list_of_users:
            if line[0] == user_name:
                signal = True
                print("to korisnicko ime je vec iskorisceno! Molimo Vas probajte neko drugo")
                break  # posto se desilo poklapanje, izlazi iz for i onda dolje sa continue vrti opet.
        if signal:
            continue
        print("Korisnicko ime je dostpuno. Molimo Vas nastavite dalje")
        break

    return user_name


def password_valid():
    while True:
        password = input("Molimo Vas unesite sifru. Imajte na umu da treba imati vise od 6 karaktera i bar jednu cifru."
                      "-1 za izlazak\n")
        if password == "-1":
            return -1
        signal = False
        for letter in password:
            for i in range(10):
                if letter == str(i):
                    signal = True

        if len(password) > 6 and signal:
            print("Sifra je prihvacena")
            break
        else:
            print("sifra nema dovoljno karaktera ili barem jednu cifru. Molimo Vas unesite ispravnu sifru.")

    return password


def name_surname_valid():
    while True:
        name = input("Molimo vas unesite name")
        surname = input("Molimo vas unesite prezime")
        if name == "" or surname == "":
            print("niste ukucali name ili prezime molimo vas ukucajte ponovo")

        else:
            break

    return name, surname


def name_valid():
    while True:
        name = input("Molimo vas unesite name")
        if name == "":
            print("niste ukucali name ili prezime molimo vas ukucajte ponovo")

        else:
            break

    return name


def surname_valid():
    while True:
        surname = input("Molimo vas unesite prezime")
        if surname == "":
            print("niste ukucali ime ili prezime molimo vas ukucajte ponovo")
        else:
            break
    return surname


def change_info(list_of_users, index_current_user):
    curent_user = list_of_users[index_current_user]
    while True:
        options_change_info()
        chosen_op = input()

        if chosen_op == '1':
            n_name = name_valid()
            curent_user[2] = n_name
            print("uspjesno promjenjeno ime")

        elif chosen_op == '2':
            n_surname = surname_valid()
            curent_user[3] = n_surname
            print("uspjesno promjenjeno prezime")

        elif chosen_op == '3':
            n_password = password_valid()
            curent_user[1] = n_password
            print("uspjesno promjenjena password")

        elif chosen_op == '4':
            return
        else:
            print("MOlimo Vas unesite ispravnu opciju")


def options_unreg_user():
    print("Dobar dan, dobro dosli na meni. Molimo vas izaberite jednu od sledecih akcija:")
    print("1 za prijavu na sistem")
    print("2 za registraciju")
    print("3 za izlazak iz aplikacije")
    print("4 za pregled dostupnih filmova")
    print("5 za pretragu filmova")
    print("6 za pretragu termina")


def options_reg_kup():
    print("Prijava uspjesna. Molimo vas izaberite jednu od sledecih akcija:")
    print("1 za odjavu sa sistema")
    print("2 za izmenu licnih podataka")
    print("3 za izlazak iz aplikacije")
    print("4 za pregled dostupnih filmova")
    print("5 za pretragu filmova")
    print("6 za pretragu termina")
    print("7 za rezervaciju karata ")
    print("8 za pregled rezervisanih karata ")
    print("9 za ponistavanje rezervacije")


def options_reg_prod():
    print("Prijava kao prodavac uspjesna. Molimo vas izaberite jednu od sledecih akcija:")
    print("1 za povratak nazad")
    print("2 za izmenu licnih podataka")
    print("3 za izlazak iz aplikacije")
    print("4 za pregled dostupnih filmova")
    print("5 za pretragu filmova")
    print("6 za pretragu termina")
    print("7 za rezervaciju karata")
    print("8 za pregled rezervisanih karata")
    print("9 za ponistavanje rezervisanih/prodatih karata")
    print("10 za pretragu karata")
    print("11 za direktnu prodaju karata")
    print("12 za prodaju rezervisane karte")
    print("13 za izmenu karte")
    print("14 za Ponistavanje rezervacija")


def options_reg_men():
    print("Prijava kao menadzer uspjesna. Molimo vas izaberite jednu od sledecih akcija:")
    print("1 za povratak nazad.")
    print("2 za izmenu licnih podataka.")
    print("3 za izlazak iz aplikacije")
    print("4 za registrovanje prodavaca")
    print("5 za registrovanje menadzera")
    print("6 za pregled dostupnih filmova")
    print("7 za pretragu filmova")
    print("8 za pretragu termina")
    print("9 za dodavanje projekcija")
    print("10 za mijenjanje projekcija")
    print("11 za sklanjanje projekcija")
    print("12 za dodavanje filma")
    print("13 za mijenjanje filma")
    print("14 za brisanje filma")
    print("15 za izvjestaje")
    print("16 za generisanje termina")


def options_change_info():
    print("molimo vas izaberite sta zelite da promjenite:")
    print("1 za ime")
    print("2 za prezime")
    print("3 za sifru")
    print("4 za nazad")


def writing_user(ime_fajla, list_of_users):
    fajl = open(ime_fajla, "w")
    fajl.write("")
    fajl.close()

    fajl = open(ime_fajla, "a")
    for line in list_of_users:
        for i in range(4):
            fajl.write(line[i] + "|")
        fajl.write(line[4] + "\n")
    fajl.close()
    return


def last_char_removal(the_list):
    index = 0
    for x in the_list:
        the_list[index] = x[:-1]  # makne zadnji karakter svakog elementa
        index = index + 1

    return the_list


def open_movies(file_name):
    file = open(file_name, "r")
    list_of_movies = file.readlines()
    list_of_movies = last_char_removal(list_of_movies)  # makne /n
    list_chars = ["Naziv filma", "Zanr", "Trajanje", "Reziser", "Glavne uloge", "Zemlja porijekla",
                  "Godina proizvodnje", "Skraceni opis filma"]

    movies_dict = {}
    for element in list_of_movies:
        characteristics = element.split("|")
        name = characteristics[0]
        movies_dict[name] = {}  # napravim da je ime filma kljuc, a da je on sam novi dict
        characteristics.pop(0)  # maknem ime filma/ ili zelim da ostavi? mislim da ne/ treba mi
        index = 0
        for char in characteristics:
            movies_dict[name][list_chars[index+1]] = char

            # liste characteristics. On je sam dictionari, i stvaram mu kljuc sa drugom []. taj kljuc ima vrednost char
            index = index + 1

    return movies_dict


def char_list_ret():
    list_chars = ["Naziv filma", "Zanr", "Trajanje", "Reziser", "Glavne uloge", "Zemlja porijekla",
                  "Godina proizvodnje", "Skraceni opis filma"]
    return list_chars


def available_movies(movies_dict):
    for movie in movies_dict:
        print(movie)
        for char in movies_dict[movie]:
            print(char + ": " + movies_dict[movie][char])

        print()


def list_chars():
    print(" dostupni kriterijumi su: ")
    chars = char_list_ret()
    index = 1
    for char in chars:
        print(index, ". " + char + " ")
        index = index + 1


def crit_check(criterium):

    for i in range(8):  # ima ih osam
        if criterium == str(i+1):
            return False

    return True


def search_movies_module(movies_dict, criterium, value):
    characteristic = char_list_ret()[int(criterium)-1]
    appropriate_movies_dict = {}
    if characteristic == "Naziv filma":
        for movie in movies_dict:
            if movie.lower() == value:  # jer value je vrednost kriterijuma sto jeste ime;
                appropriate_movies_dict[movie] = movies_dict[movie]
        return appropriate_movies_dict

    for movie in movies_dict:
        curr_movie_val = smm_divide_value(movies_dict[movie][characteristic])
        for x in curr_movie_val:
            if value == x:
                appropriate_movies_dict[movie] = movies_dict[movie]
                break

    if criterium == '3':
        appropriate_movies_dict = special_crit_3(movies_dict, criterium, value)
    return appropriate_movies_dict


def smm_divide_value(value_list):
    value_list = value_list.lower()
    value = value_list.split(",")
    return value


def search_movies(movies_dict):
    appropriate_movies_dict = movies_dict
    while True:
        list_chars()
        criterium = input("molim vas izberite kriterijum odabirom odgovarajuceg broja\n")
        while crit_check(criterium):
            criterium = input("izgleda da niste unije moguci broj. MOLIM VAS probajte oept i unesite "
                              "odgovarajuci broj\n")

        crit_value = criterium_value(criterium)

        appropriate_movies_dict = search_movies_module(appropriate_movies_dict, criterium, crit_value)
        table_showcase_2(appropriate_movies_dict, "Film")
        if rep():
            break


def available_movies_pure(movies_dict):
    if movies_dict == {}:
        print("Nema odgovarajucih filmova u katalogu")
        return
    movies_str = ""
    for key in movies_dict:
        movies_str = movies_str + key + ", "
    # ovo je kraj unosa covjeka. Sada treba da krene pretraga, nakon koje se sve ponavlja
    movies_str = movies_str[:-2]
    print("**************************************************************")
    print(movies_str)
    print("**************************************************************")


def rep():
    while True:
        print("da li zelite da unese jos neki kriterijum i dalje suzite izbor?")
        print("1 Da")
        print("2 Ne")
        chosen = input()
        if chosen != "1" and chosen != "2":
            print("pogresan broj")
            continue
        else:
            break

    if chosen == "2":
        return True
    else:
        return False


def criterium_value(criterium):
    if criterium != '3':
        crit_value = input("molim vas unesite vrednost\n")
        crit_value = crit_value.lower()
    else:
        crit_value = time_crit()
        print(crit_value)

    return crit_value


def time_crit():
    min = eval(input("ukucajte minimalnu duzinu trajanja(za specificnu duzinu ukucajte je dva puta)\n"))
    max = eval(input(" ukucajte maksimalnu duzinu trajanja\n"))
    return min, max


def special_crit_3(movies_dict, criterium, value):
    appropriate_movies_dict = {}
    min = value[0]
    max = value[1]

    for movie in movies_dict:
        length = int(movies_dict[movie]["Trajanje"])
        if min <= length <= max:
            appropriate_movies_dict[movie] = movies_dict[movie]
    return appropriate_movies_dict


###################################################################################################################
def table_showcase_2(upper_dictionary, upper_key_name):
    max_char = ""
    l_max_char = 0
    max_char_val = ""
    l_max_char_val = 0
    max_stars = 0

    for upper_key in upper_dictionary:
        if len(upper_key) > len(max_char_val):
            max_char_val = upper_key
        for lower_key in upper_dictionary[upper_key]:
            if len(lower_key) > len(max_char):
                max_char = lower_key
            if len(upper_dictionary[upper_key][lower_key]) > len(max_char_val):
                max_char_val = upper_dictionary[upper_key][lower_key]

    l_max_char = len(max_char)
    s_max_char = ""

    for x in max_char:
        s_max_char = s_max_char + " "

    l_max_char_val = len(max_char_val)
    s_max_char_val = ""

    for x in max_char_val:
        s_max_char_val = s_max_char_val + " "

    all_stars = l_max_char_val + l_max_char + 4 + 3  # 4 zbog 2*2 razmaka a 3 zbog tri reda zvjezdica

    for upper_key in upper_dictionary:
        custom_print(all_stars, "-")
        print("| " + upper_key_name + s_max_char[len(upper_key_name):] + " |", end="")  # ovo u sredini za ta mjesta
        print(" " + upper_key + s_max_char_val[len(upper_key):] + " |")
        custom_print(all_stars, "-")
        for lower_key in upper_dictionary[upper_key]:
            print("| " + lower_key + s_max_char[len(lower_key):] + " |", end="")
            lower_temp_value = upper_dictionary[upper_key][lower_key]
            print(" " + lower_temp_value + s_max_char_val[len(lower_temp_value):] + " |")
            custom_print(all_stars, "-")
        custom_print(all_stars, "*")


def custom_print(number, character):
    while number > 0:
        print(character, end="")
        number = number - 1
    print()
