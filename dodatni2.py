import dodatni as dod
import random
import datetime
name_current_user = "Stefan Nalcic"


def theater_chars():
    theater_chars = ["Sifra", "Naziv", "Broj redova", "Broj kolona"]
    return theater_chars


def open_generic(file_name, listing_function):  # second par is function
    file = open(file_name, "r")
    list_of_elements = file.readlines()
    list_of_elements = dod.last_char_removal(list_of_elements)
    upper_dict = {}
    for lower_dict in list_of_elements:
        characteristics = lower_dict.split("|")
        codename = characteristics[0]
        upper_dict[codename] = {}
        characteristics.pop(0)
        index = 0
        for char in characteristics:
            upper_dict[codename][listing_function()[index+1]] = char
            index = index + 1

    print(upper_dict)
    file.close()
    return upper_dict


def split_element(element):
    element = element.split(",")
    return element


def write_generic(upper_dict, file_name, keys_function):
    file = open(file_name, "w")
    file.write("")
    file.close()

    file = open(file_name, "a")
    for lower_dict in upper_dict:
        temp_line = ""
        file.write(lower_dict + "|")
        for element in upper_dict[lower_dict]:
            element_value = split_element(upper_dict[lower_dict][element])
            # svakako uvijek vrati kao listu, samo sto je nekad sa jednim elementom!

            temp_elements = ""

            for lower_element_value in element_value:
                temp_elements = temp_elements + lower_element_value + ","
            temp_elements = temp_elements[:-1]
            temp_line = temp_line + temp_elements + "|"
        temp_line = temp_line[:-1]
        temp_line = temp_line + "\n"
        file.write(temp_line)


def open_theater(file_name):
    file = open(file_name, "r")
    list_of_theaters = file.readlines()
    list_of_theaters = dod.last_char_removal(list_of_theaters)
    theaters_dict = {}
    for theater in list_of_theaters:
        characteristics = theater.split("|")
        codename = characteristics[0]
        theaters_dict[codename] = {}
        characteristics.pop(0)
        index = 0
        for char in characteristics:
            theaters_dict[codename][theater_chars()[index+1]] = char
            index = index + 1

    print(theaters_dict)
    return theaters_dict


def list_theaters(theaters_dict):
    for theater in theaters_dict:  # movie je onda key glavnog!
        print(theater)
        for char in theaters_dict[theater]:
            print(char + ": " + theaters_dict[theater][char])

        print()


def list_theaters_pure(theaters_dict):
    for theater in theaters_dict:
        print(theater, end="   ")
    print()


def days_time_gen():
    days = ["Ponedeljak", "Utorak", "Srijeda", "Cetvrtak", "Petak", "Subota", "Nedelja"]
    times = [9*60, 12*60, 15*60, 18*60, 21*60, 24*60]  # trebace mi za racunanje, filmovi su u minutima
    return days, times


def theatres_list():
    theaters = ["A1", "A2", "A3", "B1", "B2", "B3"]
    return theaters


def projection_chars():
    project_chars = ["Sifra", "Sala", "Vrijeme pocetka", "Vrijeme kraja", "Dani", "Film", "Cena"]
    return project_chars


def generate_projections(theaters_dict, movies_dict):

    days, times = days_time_gen()
    project_chars = projection_chars()
    projection_code = 0000
    projections_dict = {}


def generate_projection_determ(movies_dict):
    random.seed()
    index = 0
    days, time = days_time_gen()
    theaters = theatres_list()
    projections_dict = {}
    for movie in movies_dict:
        rand_time = random.randint(0, 4)
        rand_day = random.randint(0, 6)
        rand_price = random.randint(0, 500)
        rand_tht = random.randint(0, 5)
        projections_dict[code_setup_projection(index)] = (
            projection_generator(index, movies_dict[movie], time[rand_time], theaters[rand_tht], days[rand_day],
                                 rand_price, movie))  # jer movie je sam key
        index = index + 1
    return projections_dict


def projection_generator(code, movie, time, theatre, days, price, movie_name):
    # ovo ce da napravi samo jednu projekciju i vrati je kao dict
    project_chars = projection_chars()

    charac_2, charac_3 = special_chars(time, movie)
    projection = {project_chars[1]: theatre, project_chars[2]: charac_2, project_chars[3]: charac_3,
                  project_chars[4]: days, project_chars[5]: movie_name, project_chars[6]: str(price)}
    return projection


def special_chars(time, movie):
    charac_2 = int(time / 60)
    charac_3 = time + int(movie["Trajanje"])

    if charac_2 < 10:
        charac_2 = "0" + str(charac_2) + ":" + "00"
    else:
        charac_2 = str(charac_2) + ":" + "00"

    charac_3_ost = charac_3 % 60
    charac_3 = int(charac_3/60)
    if charac_3 < 10:
        charac_3 = "0" + str(charac_3) + ":" + str(charac_3_ost)
    else:
        charac_3 = str(charac_3) + ":" + str(charac_3_ost)

    return charac_2, charac_3


def code_setup_projection(code):
    if code < 10:
        code = "000" + str(code)
    elif code < 100:
        code = "00" + str(code)
    elif code < 1000:
        code = "0" + str(code)
    else:
        code = str(code)
    return code

########################################################################


def terms_chars_ret():
    list = ["Sifra", "Datum"]
    return list


def pull_termins(projects_dir):
    termins_dir = {}
    for projection in projects_dir:
        index = 0
        for day in projects_dir[projection]["Dani"].split(","):  # odradi dan za svaku op pojedinacno
            code = projection + "A" + chr(65 + index)  # 65 je broj od "A" pa ovako nastane i b itd. do AZ
            date = date_finder(day)
            termin = {
                # "Sifra": code,
                "Datum": date
            }
            termins_dir[code] = termin
            index = index + 1

            code = projection + "A" + chr(65 + index)  # 65 je broj od "A" pa ovako nastane i b itd. do AZ
            date = date_finder(day)
            date = next_date(date)
            termin = {
                # "Sifra": code,
                "Datum": date
            }
            termins_dir[code] = termin
            index = index + 1

    return termins_dir


def pull_termins_call(terms_dict, projects_dict):

    keys_to_pop = []

    new_terms = pull_termins(projects_dict)
    for key in new_terms:
        terms_dict[key] = new_terms[key]

    for key in terms_dict:
        present = 0
        for ker_new in new_terms:
            if key == ker_new:
                present = 1
        if present == 0:
            keys_to_pop.append(key)

    for key in keys_to_pop:
        terms_dict.pop(key)


def day_to_number(day):
    day = day.lower()
    if day == "ponedeljak":
        return 1
    elif day == "utorak":
        return 2
    elif day == "srijeda":
        return 3
    elif day == "cetvrtak":
        return 4
    elif day == "petak":
        return 5
    elif day == "subota":
        return 6
    elif day == "nedelja":
        return 7


def date_finder(projection_day):  # proslijedjuje se dan bukvalno
    current_time = datetime.datetime.now()
    curr_day = current_time.day
    curr_moth = current_time.month
    curr_year = current_time.year

    week_day = current_time.weekday() + 1
    projection_day = projection_day = day_to_number(projection_day)

    if projection_day >= week_day:
        curr_day = curr_day + projection_day - week_day  # ista nedelja, oduzme trenutna dodati odredjeni
    else:
        curr_day = curr_day + 7 - (week_day - projection_day)

    if curr_day > 28 and curr_moth == 2:
        curr_moth = curr_moth + 1
        curr_day = curr_day - 28

    elif curr_day > 30 and (curr_moth == 4 or curr_moth == 6 or curr_moth == 9 or curr_moth == 11):
        curr_moth = curr_moth + 1
        curr_day = curr_day - 30
    elif curr_day > 31:
        curr_moth = curr_moth + 1
        curr_day = curr_day - 31

    if curr_moth > 12:
        curr_moth = curr_moth - 12
        curr_year = curr_year + 1

    if curr_day <= 9:
        final_day = '0' + str(curr_day)
    else:
        final_day = str(curr_day)

    if curr_moth <= 9:
        final_moth = '0' + str(curr_moth)
    else:
        final_moth = str(curr_moth)

    date = final_day + "." + final_moth + "." + str(curr_year) + "."
    return date


def next_date(curr_date):
    dates = curr_date.split(".")
    curr_day = int(dates[0])
    curr_moth = int(dates[1])
    curr_year = int(dates[2])

    curr_day = curr_day + 7

    if curr_day > 28 and curr_moth == 2:
        curr_moth = curr_moth + 1
        curr_day = curr_day - 28

    elif curr_day > 30 and (curr_moth == 4 or curr_moth == 6 or curr_moth == 9 or curr_moth == 11):
        curr_moth = curr_moth + 1
        curr_day = curr_day - 30
    elif curr_day > 31:
        curr_moth = curr_moth + 1
        curr_day = curr_day - 31

    if curr_moth > 12:
        curr_moth = curr_moth - 12
        curr_year = curr_year + 1

    if curr_day <= 9:
        final_day = '0' + str(curr_day)
    else:
        final_day = str(curr_day)

    if curr_moth <= 9:
        final_moth = '0' + str(curr_moth)
    else:
        final_moth = str(curr_moth)

    date = final_day + "." + final_moth + "." + str(curr_year) + "."
    return date


def search_by_term(terms_dict, projects_dict):
    while True:
        search_by_term_ops()
        typed = input()

        if typed == '1' or '2' or '4' or '5':
            print()  # trazi po projects_dict
        elif typed == '3':
            print()  # trazi po terms dict
        elif typed == '6':
            return
        else:
            print("niste izabrali ispravno. molimo vas probajte ponovo")
            continue


def search_by_term_ops():
    print("molim vas unesite izaberite nacin pretrage")
    print("1. po filmovima")
    print("2. po salama")
    print("3. po datumu")
    print("4. po pocetku odrzavanja")
    print("5. po kraju odrzavanja")
    print("6. nazad")


def search_by_project_element(index, value):

    if index == 1:
        karakteristika = "Film"
    elif index == 2:
        karakteristika = "Sala"
    elif index == 4:
        karakteristika = "Vrijeme pocetka"
    else:
        karakteristika = "Vrijeme kraja"

    results = {}
    for projection in projects_dict:
        if projects_dict[projection][karakteristika] == value:
            results[projection] = projects_dict[projection]
            results[projection]["Datum"] = termin_project_connector(value)

    return results


def display_upper_dict(upper_dict):
    for lower_dict in upper_dict:
        print(lower_dict)  # za ime
        for element in lower_dict:
            print(element + ":" + lower_dict[element])  # poslije mogu da na napravim da bude specijalizovano
            # kao sto i treba da bude realno


def search_by_term_date(value):
    result = {}
    for termin in terms_dict:
        if terms_dict[termin]["Datum"] == value:
            result[value[:-2]] = projects_dict[termin_project_connector(value)]
            result[value]["Datum"] = terms_dict[termin]["Datum"]
    return result


def termin_project_connector(lower_dict_key):
    if len(lower_dict_key) == 6:
        key = lower_dict_key[:-2]
        return key
    else:
        dates = []
        for code in terms_dict:
            if code[:-2] == lower_dict_Key:
                dates.append(terms_dict[code]["Datum"])
        return dates


##########################################################################################


def sbt_upgraded(projects_dict, terms_dict):
    #  combine function
    combined = combiner(projects_dict, terms_dict)
    #  searching function

    result = combined
    while True:

        search_by_term_ops()
        index = input()

        if index == '1':
            karakteristika = "Film"
        elif index == '2':
            karakteristika = "Sala"
        elif index == '4':
            karakteristika = "Vrijeme pocetka"
        elif index == '3':
            karakteristika = "Datum"
        elif index == '5':
            karakteristika = "Vrijeme kraja"
        elif index == '6':
            return
        else:
            print("pogresno izabrano")
            continue

        value = input("molimo vas ukucajte vrednost\n")
        result = sbtu_searcher(result, karakteristika, value)
        table_showcase(result, "Film")
        if dod.rep():
            break


def combiner_depricated(projects_dict, terms_dict):
    combination = {}
    for project in projects_dict:
        dates = []
        for termin in terms_dict:
            if termin[:-2] == project:
                dates.append(terms_dict[termin]["Datum"])
        combination[project] = projects_dict[project]
        combination[project]["Datum"] = dates

    return combination


def combiner(projects_dict, terms_dict):
    combination = {}
    for project in projects_dict:
        dates = []
        for termin in terms_dict:
            if termin[:-2] == project:  # jer onda izjednaca broj sa brojem, pametno/ feburar 2024
                dates.append(terms_dict[termin]["Datum"])
        combination[project] = combiner2_project_copying(projects_dict, project)
        combination[project]["Datum"] = dates

    return combination


def combiner2_project_copying(projects_dict, project):
    copied_project = {}
    for key in projects_dict[project]:
        copied_project[key] = projects_dict[project][key]
    return copied_project


# POPRAVLJEN KOMBINER


def sbtu_searcher(combined, characteristic, value):
    result = {}
    if characteristic == "Datum":
        for project in combined:
            for date in combined[project]["Datum"]:
                if date == value:
                    result[project] = combined[project]
        return result

    for project in combined:
        if combined[project][characteristic] == value:
            result[project] = combined[project]

    return result


def sbtu_showcase(result):
    def date_string():
        date_all = ""
        for date in result[movie]["Datum"]:
            date_all = date_all + date + ", "
        date_all = date_all[:-2]  # da maknem zadnji ", "
        return date_all

    if result == {}:
        print("izgleda da nema rezultata. Da li ste pravilno ukucali vrednost?")
    for movie in result:
        print("Naziv filma: " + result[movie]["Film"])
        print("Oznaka sale: " + result[movie]["Sala"])
        print("Datum odrzavanja: " + date_string())
        print("Vrijeme pocetka projekcije: " + result[movie]["Vrijeme pocetka"])
        print("Vrijeme kraja projekcije: " + result[movie]["Vrijeme kraja"])
        print("*****************************************************************************************************")


###################################################################################


def projections_lists(type):
    times = ["09:00", "12:00", "15:00", "18:00", "21:00"]
    days = ["Ponedeljak", "Utorak", "Srijeda", "Cetvrtak", "Petak", "Subota", "Nedelja"]
    theatres = theatres_list()

    if type == "Vrijeme":
        return times
    elif type == "Dani":
        return days
    elif type == "Sala":
        return theatres
    else:
        return -1


def projection_validity_check(projects_dict, project_dict, key='0'):
    tokens_dict = projection_vc_skeleton(projects_dict)
    time = project_dict["Vrijeme pocetka"]
    theater = project_dict["Sala"]
    days = split_element(project_dict["Dani"])
    skeleton_uptake(projects_dict, tokens_dict, key)

    for day in days:
        if tokens_dict[day][theater][time] == 1:
            return 1

    return 0  # ako je prosla for petlja znaci 0 je i stvaranje je omoguceno


def projection_vc_skeleton(projects_dict):
    days = ["Ponedeljak", "Utorak", "Srijeda", "Cetvrtak", "Petak", "Subota", "Nedelja"]
    theaters = theatres_list()
    times = ["09:00", "12:00", "15:00", "18:00", "21:00"]
    times_av = [0, 0, 0, 0, 0, 0]
    tokens_dict = {}

    for day in days:
        tokens_dict[day] = {}
        for theater in theaters:
            theater_unit_dict = {}
            for time in times:
                theater_unit_dict[time] = 0
            tokens_dict[day][theater] = theater_unit_dict

    return tokens_dict


def skeleton_uptake(projects_dict, tokens_dict, key='0'):
    for project in projects_dict:
        for single_day in split_element(projects_dict[project]["Dani"]):
            if key != project:
                tokens_dict[single_day][projects_dict[project]["Sala"]][projects_dict[project]["Vrijeme pocetka"]] = 1


def add_projection_call(projects_dict, movies_dict, d_projects_dict):
    while True:
        success = add_projection(projects_dict, movies_dict, d_projects_dict)
        if success != 1:
            print("operacija uspjesno obavljena")
            break
        else:
            while True:
                print("operacija neuspjesno obavljena. Da li zelite da probate opet? \n 1 za Da \n 2 za Ne")
                wish = input()
                if wish == '1':
                    breakage = 0
                    break

                elif wish == '2':
                    breakage = 1
                    break
                else:
                    print("pogresan izbor, probajte opet. Moguce operacije su ili 1. ili 2.!!!!!!")
            if breakage == 1:
                break


def add_projection(projects_dict, movies_dict, d_projects_dict):
    days = projections_lists("Dani")
    times = projections_lists("Vrijeme")
    theatres = theatres_list()
    day = ""
    days = ""
    theatre = ""
    time = ""
    movie = ""

    movie = ap_entries_movies(movies_dict)
    days = ap_entries_days("Dani")
    theatre = ap_entries("Sala")
    time = ap_entries("Vrijeme")
    end_time = end_time_calc(time, movies_dict[movie]["Trajanje"])
    price = "350"

    made_projection = ap_alignment(movie, days, theatre, time, end_time, price)

    if projection_validity_check(projects_dict, made_projection) == 0:
        code_created = code_creator(projects_dict, d_projects_dict)
        print("dodjeljenja sifra je: " + code_created)
        projects_dict[code_created] = made_projection
    else:
        print("ne moze, data projekcija je vec zauzeta")
        return 1


def ap_entries(category):
    while True:
        while True:
            ap_menus(category)
            try:
                category_num = int(input())
            except:
                print("niste unijeli ispravan broj, molim vas probajte ponovo")
            else:
                break
        if category_num < 1 or category_num > len(projections_lists(category)):
            print("izvan opsega je broj, molim vas probajte opet")
        else:
            break
    return projections_lists(category)[category_num - 1]


def ap_entries_days(category):
    active_days = [0, 0, 0, 0, 0, 0, 0]
    days = ""
    days_list = projections_lists("Dani")
    while True:
        day = ap_entries("Dani")
        active_days[days_list.index(day)] = 1
        days = days + day + ","
        while True:
            print("Da li zelite jos neki dan da dodate \n 1 za Da \n 2 za Ne")
            repetition = input()
            if repetition != "1" and repetition != "2":
                print("niste unijeli ispravnu opciju probajte opet")
            else:
                break
        if repetition == "2":
            break
    days = days[:-1]
    return ap_entries_days_str(active_days)  # dakle treba vratiti samo jedan string, sa svim izabranim


def ap_entries_days_str(activity_list):
    # znam da ima sedam clanova
    days = projections_lists("Dani")
    days_string = ""

    for x in range(7):
        if activity_list[x] == 1:
            days_string = days_string + days[x] + ","

    days_string = days_string[:-1]

    return days_string


def ap_entries_movies(movies_dict):
    while True:
        while True:
            print("Molimo vas izaberite film sa liste")
            movie_list = movies_selection(movies_dict)
            try:
                movie_num = int(input(""))
            except:
                print("Izgleda da niste unije ispravan broj, molim vas probajte ponovo")
            else:
                break
        if movie_num < 1 or movie_num > len(movie_list):
            print("broj nije u opsegu, probajte opet")
        else:
            break

    movie = movie_list[movie_num]
    return movie


def ap_entries_price():
    while True:
        try:
            print("molim vas ukucajte cijenu")
            cijena = int(input())
        except:
            print("To nije broj, molim vas prbajte ponovo")
        else:
            break
    return cijena


def ap_menus(type):

    if type == "Dani":
        print("molimo vas izaberite dan za projekciju:")
        print("1 za ponedeljak")
        print("2 za utorak")
        print("3 za srijedu")
        print("4 za cetvrtak")
        print("5 za petak")
        print("6 za subotu")
        print("7 za nedelju")
    elif type == "Vrijeme":
        print("molimo vas izaberite vrijeme za projekciju")
        print("1 za 09:00")
        print("1 za 12:00")
        print("1 za 15:00")
        print("1 za 18:00")
        print("1 za 21:00")
    elif type == "Sala":
        print("molimo vas izaberite salu za projekciju")
        print("1 za A1")
        print("2 za A2")
        print("3 za A3")
        print("4 za B1")
        print("5 za B2")
        print("6 za B3")


def movies_selection(movies_dict):
    index = 1
    movie_list = {}
    for movie in movies_dict:
        movie_list[index] = movie
        index = index + 1

    for index in movie_list:
        print(index, " za ", movie_list[index])
    return movie_list


def end_time_calc(time, movie_time):
    hour = int(time[1:2])
    hour_t = int(time[0:1])

    hours_b = hour + hour_t * 10
    movie_time = int(movie_time)
    length_h = int(movie_time / 60)
    length_m = movie_time % 60

    hours = hours_b + length_h
    if length_m > 9:
        time_str = str(hours) + ":" + str(length_m)
    elif length_m > 0:
        time_str = str(hours) + ":" + "0" + str(length_m)
    else:
        time_str = str(hours) + ":" + "00"
    return time_str


def ap_alignment(movie, days, theatre, time, end_time, price):
    made_projection = {}
    made_projection["Sala"] = theatre
    made_projection["Vrijeme pocetka"] = time
    made_projection["Vrijeme kraja"] = end_time
    made_projection["Dani"] = days
    made_projection["Film"] = movie
    made_projection["Cena"] = price
    return made_projection


def code_creator(projects_dict, d_projects_dict):
    maxcode = "0000"

    for key in projects_dict:
        if int(maxcode) < int(key):
            maxcode = key

    for key in d_projects_dict:
        if int(maxcode) < int(key):
            maxcode = key

    maxcode_n = int(maxcode)
    maxcode_n = maxcode_n + 1  # jer treba da je za 1 visi od max iskoriscenog

    if maxcode_n < 9:
        maxcode = "000" + str(maxcode_n)
    elif maxcode_n < 99:
        maxcode = "00" + str(maxcode_n)
    elif maxcode_n < 999:
        maxcode = "0" + str(maxcode_n)
    elif maxcode_n < 9999:
        maxcode = + str(maxcode_n)

    return maxcode


def delete_projection(projects_dict, d_projects_dict):
    successful = 0
    deleted_project = {}

    while True:
        projects_code = input("molim vas ukucajte sifru projekcije koju zelite da izbrisete")
        for code in projects_dict:
            if projects_code == code:
                print("projekcija pronadjena i izbrisana!")
                successful = 1
                break
        if dp_check(successful) == 1:
            break

    if successful == 1:
        deleted_project = projects_dict[projects_code]  # samo tijelo se jednaci, 0000 ce se koristiti kao key za tijelo
        projects_dict.pop(projects_code)  # mogu da korisim pc umjeso c jer je successful 1
        d_projects_dict[projects_code] = deleted_project
    print(deleted_project)


def dp_check(successful):
    if successful == 1:
        return 1
    else:
        while True:
            print("izgleda da projekcija sa datom sifrom ne postoji. da li zelite da probate opet?\n 1 za Da\n 2 za Ne")
            decision = input()
            if decision == '1':
                return 0
            elif decision == '2':
                return 1
            else:
                print("nepostoji ta mogucnost. molimo vas unesite ispravan broj")


def change_projection(projects_dict, movies_dict):
    while True:
        print("Molim vas ukucajte sifru projekcije da bi je izabrali")
        code = input()
        selected_project = {}
        found = 0
        for project in projects_dict:
            if code == project:
                found = 1
                selected_project = projects_dict[project]
                print("uspjesno izabran projekat")
                selected_project = change_proj_options(projects_dict, movies_dict, selected_project, code)
                projects_dict[project] = selected_project
                return

        if found == 0:
            print("Sifra nije ispravna. da li zelite da probate opet? 1 za Da, 2 za Ne")
            choice = choice_verificator(1, 2)
            if choice == '2':
                return
            else:
                continue


def change_proj_options(projects_dict, movies_dict, selected_project, key_proj='0'):
    while True:
        cpo_text()
        choice = choice_verificator(1, 5)
        temporary_project = {}

        for key in selected_project:
            temporary_project[key] = selected_project[key]

        if choice == '1':
            theatre = ap_entries("Sala")
            temporary_project["Sala"] = theatre
        elif choice == '2':
            time = ap_entries("Vrijeme")
            temporary_project["Vrijeme pocetka"] = time
            temporary_project["Vrijeme kraja"] = end_time_calc(time, selected_project["Trajanje"])
        elif choice == '3':
            days = ap_entries_days("Dani")
            temporary_project["Dani"] = days
        elif choice == '4':
            movie = ap_entries_movies(movies_dict)
            temporary_project["Film"] = movie
        elif choice == '5':
            price = ap_entries_price()
            temporary_project["Cena"] = price
        if projection_validity_check(projects_dict, temporary_project, key_proj) == 0:
            selected_project = temporary_project  # samo ako je ok onda moze
            return selected_project
        else:
            print("zao nam je, izgleda da je ta sala u to vrijeme tokom tog dana zauzeta, da li zelite da probate opt?")
            choice = choice_verificator(1, 2, "1. za Da, 2 za Ne")
            if choice == '1':
                continue
            else:
                break


def cpo_text():
    print("sta zelite da promjenite?")
    print("1 za salu ")
    print("2 za vrijeme pocetka")
    print("3 za dan/e")
    print("4 za film")
    print("5 za cijenu")


def choice_verificator(lower_n, higher_n, text=""):
    while True:
        while True:
            try:
                choice = input(text)
                choice_n = int(choice)
            except:
                print("niste ukucali broj , molim vas probajte ponovo")
            else:
                break

        if choice_n < lower_n or choice_n > higher_n:
            print("niste ukucali broj u ispravnom rasponu, molim vas probajte ponovo")
            continue  # ne treba ali za sada da znam
        else:
            return choice


######################################################################################################
# filmovi


def add_movie(movies_dict):
    new_movie = {}
    characteristics = {}
    characteristic = ""
    list_chars = dod.char_list_ret()

    for characteristic in list_chars:
        print("molim vas unesite " + characteristic)
        char_value = movie_input()
        characteristics[characteristic] = char_value

    if movie_length_check(characteristics["Trajanje"]):
        print("postupak neuspjesan, trajanje nije pravilno uneseno")
        return

    newm_name = characteristics["Naziv filma"]

    if movie_key_check(movies_dict, newm_name) != 1:
        characteristics.pop("Naziv filma")
        movies_dict[newm_name] = characteristics
    else:
        print("film sa ovim imenom vec postoji! postupak nije uspjesan")


def movie_input():
    while True:
        characteristic = input()
        if characteristic == "":
            print("molimo vas unesite nesto")
        else:
            break
    return characteristic


def movie_key_check(movies_dict, movie_name, key_movie='0'):
    for movie in movies_dict:
        if movie == movie_name and movie != key_movie:
            print("Ovaj film je vec prisutan!, ne moze biti dodat opet")
            return 1
    print("film moze biti dodat")
    return 0


def movie_length_check(length):
    try:
        length_broj = int(length)
    except:
        print("NISTE ISPRAVNO UNIJELI DUZINU TRAJANJA FILMA")
        return 1
    return 0


def delete_movie(movies_dict):
    print()
    movie_list = movies_selection(movies_dict)
    choice = choice_verificator(1, len(movie_list))
    movies_dict.pop(movie_list[int(choice)])


def change_movie(movies_dict):
    list_chars = dod.char_list_ret()
    movie_list = movies_selection(movies_dict)
    choice = choice_verificator(1, len(movie_list), "molimo izaberite film")  # ovako ce da izabere film
    movie_name = movie_list[int(choice)]

    print("koju karakteristiku zelite da promjenite?")

    index = 1
    for characteristic in list_chars:
        print(index, "za ", characteristic)
        index = index + 1
    choice = choice_verificator(1, len(list_chars))
    characteristic = list_chars[int(choice) - 1]

    print("molimo Vas unestie vrednost:")
    char_value = input()
    sds = 0

    if characteristic == "Trajanje":
        sds = movie_length_check(char_value)
    elif characteristic == "Naziv filma":
        sds = movie_key_check(movies_dict, movie_name, movie_name)
    elif char_value == "":
        sds = 1

    if sds == 1:
        print("operacija neuspjesna. Karakteristika nije bila pravilno ukucana.")
        return

    movies_dict[movie_name][characteristic] = char_value


#######################################################################################################


def table_showcase(upper_dictionary, upper_key_name):
    # trazenje najveceg keyija
    max_char = ""
    l_max_char = 0
    max_char_val = ""
    l_max_char_val = 0
    max_stars = 0

    for temp_key in upper_dictionary:
        if isinstance(upper_dictionary[temp_key]["Datum"], list):
            lista = upper_dictionary[temp_key]["Datum"]
            trenutni_string = ""
            for element in lista:
                trenutni_string = trenutni_string + "," + element
            trenutni_string = trenutni_string[1:]
            upper_dictionary[temp_key]["Datum"] = trenutni_string

    for upper_key in upper_dictionary:
        if len(upper_key) > len(max_char_val):
           max_char_val = upper_key
        for lower_key in upper_dictionary[upper_key]:  # sada lista imena karakteristika!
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

    # prvo ocu da ima +2 zbog razmaka i onda + 2 zbog zvjezdica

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


#####################################################################################################
# karte

def sbt_upgraded_c(projects_dict, terms_dict):
    # combine function
    combined = combiner(projects_dict, terms_dict)
    # searching function

    result = combined
    while True:

        search_by_term_ops()
        index = input()

        if index == '1':
            karakteristika = "Film"
        elif index == '2':
            karakteristika = "Sala"
        elif index == '4':
            karakteristika = "Vrijeme pocetka"
        elif index == '3':
            karakteristika = "Datum"
        elif index == '5':
            karakteristika = "Vrijeme kraja"
        elif index == '6':
            return
        else:
            print("pogresno izabrano")
            continue

        value = input("molimo vas ukucajte vrednost\n")
        result = sbtu_searcher(result, karakteristika, value)
        # prikaz
        table_showcase(result, "Film")
        if dod.rep():
            break
    return result


def simple_dict_table(simple_dict):
    max_char = ""
    l_max_char = 0
    max_char_val = ""
    l_max_char_val = 0
    max_stars = 0

    max_char, max_char_val = sdt_max(simple_dict)
    l_max_char = len(max_char)
    l_max_char_val = len(max_char_val)
    max_stars = l_max_char + l_max_char_val + 3 + 4

    smax_char = sdt_max_string(l_max_char)
    smax_char_val = sdt_max_string(l_max_char_val)

    custom_print(max_stars, "-")
    for key in simple_dict:
        print("| " + key + smax_char[len(key):] + " | ", end="")
        print(simple_dict[key] + smax_char_val[len(simple_dict[key]):] + " |")
        custom_print(max_stars, "-")
    custom_print(max_stars, "*")


def sdt_max(simple_dict):
    max_char = ""
    l_max_char = 0
    max_char_val = ""
    l_max_char_val = 0
    max_stars = 0

    for key in simple_dict:
        if len(key) > len(max_char):
            max_char = key
        if len(simple_dict[key]) > len(max_char_val):
            max_char_val = simple_dict[key]

    return max_char, max_char_val


def sdt_max_string(size):
    itself = ""
    for x in range(size):
        itself = itself + " "

    return itself


def showcase_tickets(tickets_list):
    for ticket in tickets_list:
        simple_dict_table(ticket)


def pull_tickets():
    ticket_charsl = ticket_chars()  # lista naziva elemenata
    file = open("karte.txt", "r")
    list_of_tickets = file.readlines()
    list_of_tickets = dod.last_char_removal(list_of_tickets)
    tickets_list = []
    temp_dict = {}
    # dakle lista ciji su elementi dictionaries koji jesu ticketu ii imaju sve informacije
    for line in list_of_tickets:
        list_of_characteristics = line.split("|")
        index = 0
        for char in ticket_charsl:
            temp_dict[char] = list_of_characteristics[index]
            index = index + 1
        tickets_list.append(temp_dict)
        temp_dict = {}
        file.close()
    return tickets_list


def ticket_chars():
    ticket_chars = ["Name", "Term", "Termd", "Seat", "Date", "Status"]
    return ticket_chars


def make_reservation(projects_dict, tickets_list, termins_dict, theaters_dict, caller="", bought_list=[]):
    while True:
        while True:
            termin = search_termin(projects_dict, termins_dict)
            if termin_validity(termins_dict, termin):
                break
            else:
                print("izgleda da nije uspjesno pronadjeno, da li zelite da probate opet? \n1 za Da\n 2 za Ne")
                choice = choice_verificator(1, 2)
                if choice == '1':
                    continue
                else:
                    return

        name_to_be_given = name_current_user

        if caller != "":
            name_to_be_given = make_res_prodavac_special()  # samo ako je caller proslijedjen je ovo dozvoljeno

        termin_skeleton = seats_skeleton(projects_dict, tickets_list, theaters_dict, termin)
        seats_showcase(termin_skeleton)
        while True:
            seat_chosen = input("molim vas izaberite sjediste")
            if seat_validity_check(termin_skeleton, seat_chosen) == 1:
                choice = choice_verificator(1, 2, "Da li zelite da probate opet? \n 1 za Da\n 2 za Ne")
                if choice == '1':
                    continue
                else:
                    return
            print("uspjesno odabran seat")
            break

        state = "rezervisana"

        if caller == "1":
            state = "kupljena"

        ticket_body = make_sticket(name_to_be_given, termin, seat_chosen, tickets_list, termins_dict, state)

        if caller == "1":
            take_purchase_info(bought_list, projects_dict, tickets_list, ticket_body, name_current_user)

        print("uspjeno napravljena karta. Da li zelite da rezervisete jos jednu?\n 1 za Da\n 2 za ne")
        choice = choice_verificator(1, 2)
        if choice == '2':
            break


def seats_skeleton(projects_dict, tickets_list, theatre_dict, termin):  # termin je bukvalno sifra termina.
    theatre = ""

    for project in projects_dict:  # trebacu da odredim sposobnost sale za dati termin/pretp da termin postoji
        if termin[:4] == project:
            theatre = projects_dict[project]["Sala"]

    row_total = theatre_dict[theatre]["Broj redova"]
    col_total = theatre_dict[theatre]["Broj kolona"]

    row_total_n = int(row_total)
    col_total_n = ord(col_total) - ord("A") + 1  # +1 jer ako je a onda je samo jedan red
    termin_skeleton = {}

    for x in range(row_total_n):  # stvaranje skeletona za taj termin sa sve nulama
        for cols in range(col_total_n):
            curr_col = chr(ord('A') + cols)  # za col_total = 1 je to A+0=A sto je dobro
            seat_char = str(x+1) + curr_col
            termin_skeleton[seat_char] = 0

    for ticket in tickets_list:  # sada prolazim kroz termine i popunjavam skeleton
        if ticket["Term"] == termin:  # jer ticket je samo jedan clan liste, a on je dictionary
            termin_skeleton[ticket["Seat"]] = 1

    return termin_skeleton


def seats_showcase(termin_skeleton):
    previous_key = ''

    for key in termin_skeleton:

        if key[:-1] != previous_key[:-1]:
            print()
        if termin_skeleton[key] == 0:
            print(key, end=" ")
            if len(key) == 2:
                print(" ", end="")
        else:
            print("X", end=" ")
            print("  ", end="")

        previous_key = key


def termin_validity(terms_dict, termin):
    correct = 0
    for term in terms_dict:
        if termin == term:
            correct = 1
            print("termin pronadjen")
    return correct


def seat_validity_check(termin_skeleton, chosen_seat):
    key_found = 0
    for key in termin_skeleton:
        if key == chosen_seat:
            key_found = 1
    if key_found == 0:
        print("pogresno odabran seat")
        return 1  # vraca jedan na error

    if termin_skeleton[chosen_seat] == 1:
        print("seat je vec zauzet")
        return 1
    return 0


def search_termin(projects_dict, terms_dict):  # ponudi nacine, direktno ili preko projekcija pa na termine
    print("Izaberite nacin trazenja: \n2 za pretragu\n1 za direktan unos")
    choice = choice_verificator(1, 2)
    if choice == '1':
        termin_value = input("ukucajte sifru")
        return termin_value

    search_result = sbt_upgraded_c(projects_dict, terms_dict)

    if search_result == {}:
        print("PRAZNO SRANJE GRESKA GRESKA")
        return "GRESKA"

    num_key_pair = {}
    index = 1

    for key in search_result:
        num_key_pair[str(index)] = key
        index = index + 1

    print("izaberite jednu od projekcija")
    simple_dict_table(num_key_pair)
    choice = choice_verificator(1, len(num_key_pair))

    chosen = num_key_pair[choice]

    termin = search_termin_termin(chosen, terms_dict)
    return termin


def search_termin_termin(code, termins_dict):  # na osnovu koda pronadje projekciju ponudi termine i vrati jedan od njih
    termin_results = {}
    for term in termins_dict:
        if code == term[:4]:
            termin_results[term] = {"Datum": termins_dict[term]["Datum"]}

    num_key_pair = {}
    index = 1
    for term in termin_results:
        num_key_pair[str(index)] = term
        index = index + 1
    print("izaberite koji termin zelite")
    simple_dict_table(num_key_pair)
    choice = choice_verificator(1, len(num_key_pair))

    chosen = num_key_pair[choice]
    return chosen


def make_sticket(username, termin, seat, tickets_list, terms_dict, state):
    tickets_chars = ticket_chars()
    date = ""
    ticket_body = {}
    char_values = []
    for term in terms_dict:
        if term == termin:
            date = terms_dict[term]["Datum"]
    char_values.append(username)
    char_values.append(termin)
    char_values.append(date)
    char_values.append(seat)
    char_values.append(current_date())
    char_values.append(state)

    index = 0
    for element in tickets_chars:
        ticket_body[element] = char_values[index]
        index = index + 1

    tickets_list.append(ticket_body)
    return ticket_body


def current_date():
    date = datetime.datetime.now()
    day = date.strftime("%d")
    month = date.strftime("%m")
    year = date.strftime("%Y")
    curr_date = day + "." + month + "." + year + "."
    return curr_date


def user_showt(tickets_list, termins_dict, projections_dict, special=0):
    user_tickets = determine_user_tickets(tickets_list, name_current_user)  # ovo specijalizuje da user specificno
    showable_list = user_showt_combiner(user_tickets, termins_dict, projections_dict)
    list_dict_table(showable_list, special)  # prikaz


def determine_user_tickets(tickets_list, name):
    user_tickets = []
    for ticket in tickets_list:
        if ticket["Name"] == name:
            user_tickets.append(ticket)
    return user_tickets


def user_showt_combiner(tickets_list, termins_dict, projections_dict):
    showable_list = []
    beginning = ""
    ending = ""
    movie = ""
    # treba svakom tijelu iz tickets_list da dodam! sve odgovarajuce elemente, i to u dict formi sve to stoji
    for ticket in tickets_list:
        showable_list.append(ticket_copying(ticket))  # znaci samo prebacim sve na showable prvo OPASNO POPRAVIO

    for showable_element in showable_list:
        project_code = showable_element["Term"][:4]
        showable_element["Vrijeme pocetka"] = projections_dict[project_code]["Vrijeme pocetka"]
        showable_element["Vrijeme kraja"] = projections_dict[project_code]["Vrijeme kraja"]
        showable_element["Film"] = projections_dict[project_code]["Film"]

    return showable_list


def list_dict_table(list, special=0):
    index = 1
    if special != 1:
        for dict in list:
            simple_dict_table(dict)
    else:

        for dict in list:
            print(index)
            simple_dict_table(dict)
            index = index + 1


def user_ticket_delete(tickets_list, termins_dict, projects_dict):
    while True:
        user_tickets = determine_user_tickets(tickets_list, name_current_user)
        user_showt(user_tickets, termins_dict, projects_dict, 1)
        choice = choice_verificator(1, len(user_tickets), "ukucajte broj karte koju zelite izbrisati\n")

        seat = user_tickets[int(choice)-1]["Seat"]  # minus jedan jer covjek bira od 1 a ona krece od 0
        termin = user_tickets[int(choice)-1]["Term"]
        index = specific_ticket_index(tickets_list, termin, seat)
        tickets_list.pop(index)
        choice = choice_verificator(1, 2, "Da li zelite da izbrisete jos karata,\n1 za da\n2 za ne")
        if choice == '2':
            break


def specific_ticket_index(tickets_list, termin, seat):  # ovdje mi ne treba failsafe jer vraca nesto sto sig postoji
    index = 9999
    for ticket in tickets_list:
        if ticket["Term"] == termin and ticket["Seat"] == seat:
            index = tickets_list.index(ticket)
    return index


##########################################################################


def make_res_prodavac_special():
    print("molim vas ukucajte korisicno ime ili Ime i Prezime")
    username = input()
    return username


def seller_showt(tickets_list, termins_dict, projections_dict, list_of_users, special=0):  # zbog imena i prezimena
    showable_list = seller_showt_combiner(tickets_list, termins_dict, projections_dict, list_of_users)
    list_dict_table(showable_list, special)
    # ista kao ona, samo sto sam mako prvi segment


def seller_ticket_delete(tickets_list, termins_dict, projects_dict, list_of_users):
    print("Kako zelite da nadjete zeljenu kartu?\n1 za pretragu\n2 za izbor po broju")
    choice = choice_verificator(1, 2)
    if choice == '2':
        seller_ticket_delete_lower(tickets_list, termins_dict, projects_dict, list_of_users)
    else:
        result_tickets = seller_special_search(tickets_list, termins_dict, projects_dict, list_of_users)
        std_deconstruct(result_tickets, projects_dict, tickets_list)


def seller_ticket_delete_lower(tickets_list, termins_dict, projects_dict, list_of_users):
    while True:

        seller_showt(tickets_list, termins_dict, projects_dict, list_of_users, 1)
        choice = choice_verificator(1, len(tickets_list), "ukucajte broj karte koju zelite izbrisati\n")

        tickets_list.pop(int(choice) - 1)
        if not tickets_list:
            break
        choice = choice_verificator(1, 2, "Da li zelite izbrisati jos karata\n1 za da\n2 za ne\n")
        if choice == '2':
            break


def seller_showt_combiner(tickets_list, termins_dict, projections_dict, list_of_users):
    # ovdje trebam sve one pozeljne karakteristike da spojim
    showable_list = []
    # treba svakom tijelu iz tickets_list da dodam! sve odgovarajuce elemente, i to u dict formi sve to stoji
    for ticket in tickets_list:
        showable_list.append(ticket_copying(ticket))  # znaci samo prebacim sve na showable prvo #ONDA NE KROZ APPEND

    for showable_element in showable_list:
        project_code = showable_element["Term"][:4]  # znaci prva cetri
        showable_element["Vrijeme pocetka"] = projections_dict[project_code]["Vrijeme pocetka"]
        showable_element["Vrijeme kraja"] = projections_dict[project_code]["Vrijeme kraja"]
        showable_element["Film"] = projections_dict[project_code]["Film"]
        # posto postoji samo jedan takav projection sa tom sifrom idem odmah

    for showable_element in showable_list:
        found = 0
        for user in list_of_users:
            if showable_element["Name"] == user[0]:
                found = 1
                showable_element["Ime"] = user[2]
                showable_element["Prezime"] = user[3]
        if found == 0:  # dakle ako prodje kroz sve korisnike i ovaj ne postoji, onda ide ovo
            name, surname = unreg_ticket_name_sur(showable_element["Name"])
            showable_element["Ime"] = name
            showable_element["Prezime"] = surname
        found = 0  # found se resetuje normalno

    return showable_list


def ticket_copying(ticket):
    ticket_copy = {}
    for key in ticket:
        ticket_copy[key] = ticket[key]

    return ticket_copy


def unreg_ticket_name_sur(name_surname):
    for x1 in name_surname:
        if x1 == " ":
            x = name_surname.index(" ")
            name = name_surname[:x]
            surname = name_surname[x + 1:]
            return name, surname
    return name_surname, ""


def seller_special_search(tickets_list, termins_dict, projections_dict, list_of_users):
    searchable_tickets = seller_showt_combiner(tickets_list, termins_dict, projections_dict, list_of_users)

    while True:
        result_tickets = []
        list_of_chars = find_chars_sss(searchable_tickets)
        chosen_char = ""
        chosen_char_val = ""
        chosen_char, chosen_char_val = seller_search_choice(list_of_chars)  # vrati po dva izabrana

        for searchable_ticket in searchable_tickets:  # izjednacci i stavi ona ispravni
            if searchable_ticket[chosen_char] == chosen_char_val:
                result_tickets.append(searchable_ticket)

        searchable_tickets = result_tickets
        print("rezultati pretrage:")

        seller_showt(result_tickets, termins_dict, projections_dict, list_of_users)

        choice = choice_verificator(1, 2, "Da li zelite suziti izbor dalje?\n1 za Da\n2 za Ne\n")
        if choice == '2':
            break

    return result_tickets


def find_chars_sss(list_of_dicts):
    element = list_of_dicts[0]
    list_of_chars = []
    for key in element:
        list_of_chars.append(key)

    return list_of_chars


def seller_search_choice(list_of_chars):

    index = 1
    for char in list_of_chars:
        print(index, " za " + char)
        index = index + 1
    choice = choice_verificator(1, len(list_of_chars))
    index = int(choice) - 1
    value = ""

    if list_of_chars[index] == "Vrijeme pocetka":
        choice = choice_verificator(1, 5, "1 za 09:00\n 2 za 12:00\n3 za 15:00\n4 za 18:00\n5 za "
                                        "21:00\n")
        if choice == '1':
            value = "09:00"
        if choice == '2':
            value = "12:00"
        if choice == '3':
            value = "15:00"
        if choice == '4':
            value = "18:00"
        if choice == '5':
            value = "21:00"
    elif list_of_chars[index] == "Status":
        choice = choice_verificator(1, 2, "1 za rezervisana\n2 za kupljena\n")
        if choice == '1':
            value = "rezervisana"
        if choice == '2':
            value = "kupljena"
    else:
        value = input("unesite vrednost\n")

    return list_of_chars[index], value


def std_deconstruct(search_results, projects_dict, tickets_list):

    while True:

        print("izaberite koju kartu zelite izbrisati:")
        list_dict_table(search_results, 1)
        choice = choice_verificator(1, len(search_results))
        index = int(choice) - 1
        seat = search_results[index]["Seat"]
        termin = search_results[index]["Term"]

        index_r = specific_ticket_index(tickets_list, termin, seat)
        tickets_list.pop(index_r)
        search_results.pop(index)
        if not search_results:
            print("sve su izbrisane")
            break

        choice = choice_verificator(1, 2, "Da li zelite da izbrisete jos neku?\n1 za Da\n2 za Ne\n")
        if choice == '2':
            break


######################################################################################


# 17
def selling_reserved(tickets_list, bought_list, projects_dict):
    print("Da li zelite obaviti pretragu, ili traiziti brojem?\n 1 za pretragu\n2 za po broju\n")
    choice = choice_verificator(1, 2)
    ticket_body = []
    if choice == '2':
        selling_reserved_upper(tickets_list, bought_list, projects_dict)
    else:
        while True:
            index = 9999
            seat = input("unesite broj mjesta\n")
            termin = input("unesite termin\n")

            for ticket in tickets_list:
                if ticket["Seat"] == seat and ticket["Term"] == termin:
                    index = tickets_list.index(ticket)
                    ticket_body = ticket

            if index == 9999:
                print("nije pronadjena")
                break

            if tickets_list[index]["Status"] == "kupljena":
                print("Vec ima status kupljena")
            else:
                tickets_list[index]["Status"] = "kupljena"
                tickets_list[index]["Date"] = current_date()
                take_purchase_info(bought_list, projects_dict, tickets_list, ticket_body, name_current_user)  # zbog boh

            choice = choice_verificator(1, 2, "Da li zelite promjeniti status druge?\n1 "
                                            "za Da\n2 za Ne\n")
            if choice == '2':
                break


def selling_reserved_upper(tickets_list, bought_list, projects_dict):
    while True:
        list_dict_table(tickets_list, 1)
        choice = choice_verificator(1, len(tickets_list), "Izaberite ciji status zelite promjeniti\n")
        index = int(choice) - 1

        if tickets_list[index]["Status"] == "kupljena":
            print("Status ove kartice je vec namjesten na  'kupljena' ")
        else:

            tickets_list[index]["Status"] = "kupljena"
            ticket_body = tickets_list[index]
            take_purchase_info(bought_list, projects_dict, tickets_list, ticket_body, name_current_user)

        choice = choice_verificator(1, 2, "Da li zelite promjeniti status druge "
                                       "karte?\n1 za Da\n2 za ne\n")

        if choice == '2':
            break


# 18
def ticket_change(tickets_list, projects_dict, theatre_dict):
    index = ticket_change_find_index(tickets_list)
    if index == False:
        return  # dakle ako je false onda je covjek odustao pa nestaje

    old_name = tickets_list[index]["Name"]
    old_termin = tickets_list[index]["Term"]
    old_seat = tickets_list[index]["Seat"]

    name, termin, seat = old_name, old_termin, old_seat  # izjednacava sa starim

    name, termin, seat = ticket_change_type_change(name, termin, seat)  # prima po mogucnosti nove

    if old_termin == termin and old_seat == seat:
        tickets_list[index]["Name"] = name
        print("promjena uspjesna")
        return

    termin_skeleton = seats_skeleton(projects_dict, tickets_list, theatre_dict, termin)
    if seat_validity_check(termin_skeleton, seat) == 1:
        print("Neuspjeh")

    tickets_list[index]["Name"] = name
    tickets_list[index]["Term"] = termin
    tickets_list[index]["Seat"] = old_seat


def ticket_change_find_index(tickets_list):
    termin = input("Unesite sifru termina\n")
    name = input("Unesite ime/ime i prezime \n")
    seat = input("Unesite sjediste \n")
    index = 9999
    found = 0

    while True:

        for ticket in tickets_list:
            if ticket["Name"] == name and ticket["Term"] == termin and ticket["Seat"] == seat:
                index = tickets_list.index(ticket)
                found = 1

        if found == 0:
            print("nije pronadjena karta. Da li zelite pokusati opet?\n1 za Da\n2 za Ne\n")
            choice = choice_verificator(1, 2)
            if choice == '2':
                return False
            else:
                print("probajte ponovo")
                continue
        return index


def ticket_change_type_change(name, termin, seat):
    while True:
        print("izaberite sta zelite promjeniti\n1 za ime\n2 za termin\n3 za mjesto")
        choice = choice_verificator(1, 3)

        if choice == '1':
            name = input("unesite vrednost\n")
        if choice == '2':
            termin = input("unesite vrednost\n")
        if choice == '3':
            seat = input("unesite vrednost\n")

        print("Da li zelite promjeniti jos neku komponentu?\n1 za Da\n2 za Ne")
        choice = choice_verificator(1, 2)
        if choice == '2':
            break
    return name, termin, seat


# 19
def half_hour_before(projects_dict, tickets_list):
    curr_date = current_date()
    for ticket in tickets_list:
        if ticket["Termd"] == curr_date:
            project_code = ticket["Term"][:3]
            time_str = projects_dict[project_code]["Vrijeme pocetka"]
            proj_time = hbb_time_to_minutes(time_str)
            current_time = current_time_minutes()

            minut_diff = proj_time - current_time

            if minut_diff <= 30 and minut_dif >= -30:
                tickets_list.remove(ticket)


def hhb_time_to_minutes(time):
    # time se nalazi u '00:00' obliku
    hours = int(time[:2])
    minutes = int(time[3:])

    minutes_total = hours*60 + minutes
    return minutes_total


def current_time_minutes():
    x = datetime.datetime.now()
    hours = x.strftime("%H")
    minutes = x.strftime("%M")

    hours_m = int(hours)
    minutes_m = int(minutes)

    current_minutes = hours_m*60 + minutes_m

    return current_minutes


####################################################################################


def write_movies(movies_dict):
    write_generic(movies_dict, "filmovi.txt", "0")


def write_terms(terms_dict):
    write_generic(terms_dict, "termini.txt", "0")


def write_projects(projects_dict):
    write_generic(projects_dict, "projekcije.txt", "0")


def write_d_projects(d_projects_dict):
    write_generic(d_projects_dict, "izbrisane_projekcije.txt", "0")


def write_theatres(theatre_dict):
    write_generic(theatre_dict, "Sale.txt", "0")


def write_tickets(tickets_list, file_name):
    file = open(file_name, "w")
    file.write("")
    file.close()
    file = open(file_name, "a")  # prvo se cisti dakle pa otvara opet
    writing_line = ""

    for ticket in tickets_list:
        writing_line = ""
        for key in ticket:  # posto je ovaj dictionary za svaki key zapisujem samo samu vrednost
            writing_line = writing_line + ticket[key] + "|"
        # na kraju svakog reda moram da maknem "|" i dodam novi red
        writing_line = writing_line[:-1]  # da bi mako to zadnje
        writing_line = writing_line+"\n"
        file.write(writing_line)


##################################################################################################
# izvjestai

def pull_tickets_bought():
    ticket_charsl = bought_ticks_chars()  # lista naziva elemenata
    file = open("kupljene.txt", "r")
    list_of_tickets = file.readlines()
    list_of_tickets = dod.last_char_removal(list_of_tickets)
    tickets_list = []  # ovo ce biti glavno tijeli, ime je uvijek element, a oznacava dictionary sa tc vrednostima!
    temp_dict = {}
    # dakle lista ciji su elementi dictionaries koji jesu ticketu ii imaju sve informacije
    for line in list_of_tickets:
        list_of_characteristics = line.split("|")
        index = 0
        for char in ticket_charsl:
            temp_dict[char] = list_of_characteristics[index]
            index = index + 1
        tickets_list.append(temp_dict)
        temp_dict = {}
        file.close()
    return tickets_list


def bought_ticks_chars():
    chars = ["Name", "Term", "Termd", "Seat", "Date", "Status", "Price", "prodavac"]
    return chars


def take_purchase_info(bought_list, projects_dict, tickets_dict, ticket, current_user):
    # svakako imam ono za index pa koristeci to i proslijedjeni tickets dict mogu
    temp_ticket = ticket_copying(ticket)  # da ne bi uticao na pravo
    project_code = temp_ticket["Term"][:4]
    price = projects_dict[project_code]["Cena"]

    price_int = int(price)
    price_int = (price_int + fix_prices(ticket["Termd"]) * user_sale(bought_list, ticket["Name"]))
    price = str(price_int)
    temp_ticket["Price"] = price
    temp_ticket["prodavac"] = current_user

    bought_list.append(temp_ticket)


def fix_prices(date):
    number_weekday = date_to_day(date)
    fix = 0
    if number_weekday == 1:
        fix = -50
    elif number_weekday == 5 or number_weekday == 6:
        fix = 50
    return fix


def date_to_day(date):
    day = int(date[:2])
    month = int(date[3:5])
    year = 2024

    x = datetime.datetime(year, month, day)
    weekday_num = x.weekday()
    return weekday_num


def user_sale(bought_list, user):
    total_price = 0
    for ticket in bought_list:
        if ticket["Name"] == user:
            total_price = total_price + int(ticket["Price"])
    if total_price > 5000:
        return 0.9
    else:
        return 1


###############################################################################################
# izvjestaje

def bought_create_temp(element):  # svaki element je dictionary
    temporary = {}
    for key in element:
        temporary[key] = element[key]
    return temporary


def reports(bought_list, projects_dicts):
    print("Izaberite koji izvjestaj zelite:")
    print("1 za izvjestaj a\n2 za izvjestaj b\n3 za izvjestaj c\n4 za izvjestaj d\n5 za izvjestaj e\n"
          "6 za izvjestaj f\n7 za izvjestaj g\n8 za izvjestaj h")
    choice = choice_verificator(1, 8)
    name = ""
    if choice == '1':
        result_list = reporta_call(bought_list)
        name = "reporta.txt"
    elif choice == '2':
        result_list = reportb_call(bought_list)
        name = "reportb.txt"
    elif choice == '3':
        result_list = reportc_call(bought_list)
        name = "reportc.txt"
    elif choice == '4':
        result_list = reportd_call(bought_list)
        name = "reportd.txt"
    elif choice == '5':
        result_list = reporte_call(bought_list)
        name = "reporte.txt"
    elif choice == '6':
        result_list = reportf_call(bought_list,projects_dicts)
        name = "reportf.txt"
    elif choice == '7':
        result_list = reportg_call(bought_list)
        name = "reportg.txt"
    elif choice == '8':
        result_list = reporth(bought_list)
        name = "reporth.txt"
    else:
        result_list = []

    choice = choice_verificator(1, 2, "Da li zelite da zapisete rezultat?\n1 za Da\n2 za Ne\n")
    if choice == "2":
        return
    else:
        write_tickets(result_list, name)
        print("Pisanje obavljeno")
        return


##############################


def reporta_call(bought_list):
    print("molim vas unesite datum prodaje, u XX.XX.XXXX. formatu")
    date = input()
    result = reporta(bought_list, date)
    if not result:
        print("Nema rezultata")
        print()
    else:
        list_dict_table(result)
    return result


def reporta(bought_list, date):  # ZA DATUM PRODAJE
    result_list = []
    temp_element = {}
    for element in bought_list:
        if element["Date"] == date:
            temp_element = bought_create_temp(element)
            result_list.append(temp_element)
    return result_list


##############################


def reportb_call(bought_list):
    print("molim vas unesite datum termina, u XX.XX.XXXX. formatu")
    date = input()
    result = reportb(bought_list, date)
    if not result:
        print("Nema rezultata")
        print()
    else:
        list_dict_table(result)
    return result


def reportb(bought_list, date):  # ZA DATUM TERMINA
    result_list = []
    for element in bought_list:
        if element["Termd"] == date:
            temp_element = bought_create_temp(element)
            result_list.append(temp_element)
    return result_list


#############################
# c


def reportc_call(bought_list):
    print("molim vas unesite datum prodaje, u XX.XX.XXXX. formatu")
    date = input()
    print("molim Vas unesite ime prodavca")
    name = input()
    result = reportc(bought_list, date, name)
    if not result:
        print("Nema rezultata")
        print()
    else:
        list_dict_table(result)
    return result


def reportc(bought_list, sell_date, seller):
    result_list = []
    for element in bought_list:
        if element["Date"] == sell_date and element["prodavac"] == seller:
            temp_element = bought_create_temp(element)
            result_list.append(temp_element)
    return result_list

###################################
# d


def reportd_call(bought_list):
    day, day_name = weekday_to_day()
    date = forming_date(day)

    total_amount = 0
    total_money = 0

    all_list = []

    for element in bought_list:
        if element["Date"] == date:
            total_amount = total_amount + 1
            total_money = total_money + int(element["Price"])

    dictionary = {"Prodato": str(total_amount),
                   "Ukupna cena": str(total_money),
                  "Dan": day_name}

    all_list.append(dictionary)

    list_dict_table(all_list)
    return all_list


def weekday_to_day():
    print("Molim Vas izaberite dan")
    print("1 za Ponedeljak\n2 za Utorak\n3 za Srijedu\n4 za Cetvrtak\n5 za Petak\n6 za Subotu\n7 za Nedelju\n")
    choice = choice_verificator(1, 7)
    day_name = num_to_day(choice)
    x = datetime.datetime.now()
    day = x.strftime("%d")
    week_day = x.weekday() + 1

    day = int(day) + int(choice) - week_day  # ako je izabran dan veci onda i treba plus
    return day, day_name  # kao broj


def forming_date(day):
    x = datetime.datetime.now()
    curr_month = x.strftime("%m")
    curr_year = x.strftime("%Y")

    curr_month = int(curr_month)
    curr_year = int(curr_year)

    str_day = ""
    str_month = ""

    curr_day = day
    curr_moth = curr_month
    if curr_day > 28 and curr_moth == 2:
        curr_moth = curr_moth + 1
        curr_day = curr_day - 28

    elif curr_day > 30 and (curr_moth == 4 or curr_moth == 6 or curr_moth == 9 or curr_moth == 11):
        curr_moth = curr_moth + 1
        curr_day = curr_day - 30
    elif curr_day > 31:
        curr_moth = curr_moth + 1
        curr_day = curr_day - 31

    if curr_moth > 12:
        curr_moth = curr_moth - 12
        curr_year = curr_year + 1

    # ispravak vidjen tokom prepravke

    if curr_day <= 9:
        final_day = '0' + str(curr_day)
    else:
        final_day = str(curr_day)

    if curr_moth <= 9:
        final_moth = '0' + str(curr_moth)
    else:
        final_moth = str(curr_moth)

    date = final_day + "." + final_moth + "." + str(curr_year) + "."
    return date


def num_to_day(choice):
    if choice == '1':
        return "Ponedeljak"
    elif choice == '2':
        return "Utorak"
    elif choice == '3':
        return "Srijeda"
    elif choice == '4':
        return "Cetvrtak"
    elif choice == '5':
        return "Petak"
    elif choice == '6':
        return "Subota"
    elif choice == '7':
        return "Nedelja"
    else:
        return "greska nekako"


#################################
# e


def reporte_call(bought_list):
    day, day_name = weekday_to_day()
    date = forming_date(day)

    total_amount = 0
    total_money = 0

    all_list = []

    for element in bought_list:
        if element["Termd"] == date:
            total_amount = total_amount + 1
            total_money = total_money + int(element["Price"])

    dictionary = {"Prodato": str(total_amount),
                  "Ukupna cena": str(total_money),
                  "Dan": day_name}

    all_list.append(dictionary)

    list_dict_table(all_list)
    return all_list

################################
# g


def reportg_call(bought_list):
    day = 0
    date = ""
    print("Da li zelite da ukucate dan u XX formati ili po danu u nedelji?")
    choice = choice_verificator(1, 2, "1 za XX\n2 za dane u nedelji\n")
    if choice == '2':
        day, day_name = weekday_to_day()
        date = forming_date(day)
    else:
        while True:
            print("unesite dan u XX formatu")
            try:
                day = int(input())
            except:
                "molim vas unesite samo brojeve"
            else:
                break
        date = forming_date(day)

    name = input("unesite ime prodavca\n")

    result = reportg(bought_list, date, name)
    return result


def reportg(bought_list, selling_date, seller):
    total_amount = 0
    total_money = 0

    all_list = []

    for element in bought_list:
        if element["Date"] == selling_date and element["prodavac"] == seller:
            total_amount = total_amount + 1
            total_money = total_money + int(element["Price"])

    dictionary = {"Prodato": str(total_amount),
                  "Ukupna cena": str(total_money),
                  "prodavac": seller,
                  "dan": str(selling_date)}

    all_list.append(dictionary)

    list_dict_table(all_list)
    return all_list


##################################
# h


def reporth(bought_list):
    result_list = reporth_list_gen(bought_list)

    for seller in result_list:
        for key in bought_list:
            if seller["prodavac"] == key["prodavac"]:
                sum = int(seller["ukupna cena"]) + int(key["Price"])
                sum_str = str(sum)
                seller["ukupna cena"] = sum_str

    list_dict_table(result_list)
    return result_list


def reporth_list_gen(bought_list):
    real_list = []
    list_sellers = []
    empty_dict = {"prodavac": "",
                  "ukupna cena": "0"}

    temp_empty_dict = empty_dict

    for key in bought_list:
        seller = key["prodavac"]
        if list_sellers.count(seller) == 0:

            list_sellers.append(seller)

    for element in list_sellers:
        empty_dict = {"prodavac": element,
                      "ukupna cena": "0"}
        real_list.append(empty_dict)

    return real_list

#############################
# f


def reportf_call(bought_list,projects_dicts):
    print("molim vas unesite film")
    chosen_movie_name = input()
    total_price = 0
    total_price_str = ""
    real_list = []

    for ticket in bought_list:
        project_code = ticket["Term"][0:4]
        movie_name = projects_dicts[project_code]["Film"]
        if chosen_movie_name == movie_name:
            total_price = total_price + int(ticket["Price"])

    total_price_str = str(total_price)
    temp_dict = {"Film": chosen_movie_name,
                 "Ukupna cena": total_price_str}

    real_list.append(temp_dict)
    list_dict_table(real_list)
    return real_list



