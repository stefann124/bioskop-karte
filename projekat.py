import dodatni as dod
import dodatni2 as dod2

index_current_user = "greska"
name_current_user = ""


def login(list_of_users):
    while True:
        user_name = (input("molimo vas unesite korisnicko ime \n"))
        password = (input("molimo vas unesite sifru \n"))

        name_t = False
        password_t = False
        global index_current_user  # index trenutnog curent_usera
        index_user = -1

        for line in list_of_users:
            if line[0] == user_name:
                name_t = True
                if line[1] == password:
                    password_t = True
                    index_user = list_of_users.index(line)
                    index_current_user = index_user
                    break
                else:
                    break

        if name_t and password_t:
            print("uspjesno ste se ulogovali!")
            name_current_user = list_of_users[index_user][0]
            dod2.name_current_user = list_of_users[index_user][0]
            return list_of_users[index_user][4]
        else:
            while True:
                attempt = input("niste se uspjesno ulogovali, da li zelite da probate opet?\n 1 za Da \n 2 za Ne \n")
                if attempt == '1':
                    break
                elif attempt == '2':
                    return -1
                else:
                    print("data komanda nije prepoznata, molimo vas probajte ponovo")


def registration(list_of_users, user_class):
    print("da bi se registrovali bicete pitani da redom upisete: korisnicko ime, sifru, ime, prezime")
    user_name = dod.user_name_valid(list_of_users)
    if user_name == -1:
        return
    password = dod.password_valid()
    if password == -1:
        return

    name, surname = dod.name_surname_valid()

    nov_niz = []
    nov_niz.append(user_name)
    nov_niz.append(password)
    nov_niz.append(name)
    nov_niz.append(surname)
    nov_niz.append(user_class)

    list_of_users.append(nov_niz)
    return


def starting_menu_unreg_user(list_of_users):
    while True:
        dod.options_unreg_user()
        chosen_op = input()

        if chosen_op == '1':
            user_class = login(list_of_users)
            if user_class == -1:  # ovo je ako je bilo neuspjesno vraca na loop
                continue
            if call_menu(list_of_users, user_class):  # u slucaju da je curent_user izabrao odjavu vraca ns u posrednika
                return  # i posrednik vraca null ovdje pa ide samo continue, a ako izadji onda -3!

        elif chosen_op == '2':
            registration(list_of_users, "kupac")

        elif chosen_op == '3':
            return -1
        elif chosen_op == '4':
            dod.table_showcase_2(movies_dict, "Film")
        elif chosen_op == '5':
            dod.search_movies(movies_dict)
        elif chosen_op == '6':
            dod2.sbt_upgraded(projects_dict, terms_dict)

        else:
            print("Molimo Vas izaberite jednu od 6 dostupnih opcija.")


def call_menu(list_of_users, user_class):
    if user_class == "kupac":
        if menu_reg_kup(list_of_users):  # ako izaberu odjava vraca se null, pa if NE vazi i ide return,!
            return -3
        else:
            return
    elif user_class == "prodavac":
        if menu_reg_prod(list_of_users):
            return -3
        else:
            return

    elif user_class == "menadzer":
        if menu_reg_men(list_of_users):
            return -3
        else:
            return


def menu_reg_kup(list_of_users):
    while True:
        dod.options_reg_kup()
        chosen_op = input()

        if chosen_op == '1':
            return

        elif chosen_op == '2':
            dod.change_info(list_of_users, index_current_user)

        elif chosen_op == '3':

            return -3
        elif chosen_op == '4':
            dod.available_movies(movies_dict)
        elif chosen_op == '5':
            dod.search_movies(movies_dict)
        elif chosen_op == '6':
            dod2.sbt_upgraded(projects_dict, terms_dict)
        elif chosen_op == '7':
            dod2.make_reservation(projects_dict, tickets_list, terms_dict, theatres_dict)
        elif chosen_op == '8':
            dod2.user_showt(tickets_list, terms_dict, projects_dict)
        elif chosen_op == '9':
            dod2.user_ticket_delete(tickets_list, terms_dict, projects_dict)
        else:

            print("ova opcija jos uvijek nije implementirana, molimo vas izaberite neku drugu")


def menu_reg_prod(list_of_users):
    while True:
        dod.options_reg_prod()
        chosen_op = input()

        if chosen_op == '1':
            return
        elif chosen_op == '2':
            dod.change_info(list_of_users, index_current_user)

        elif chosen_op == '3':
            return -3  # ovo bi trebao da je izlaz iz aplikacije
        elif chosen_op == '4':
            dod.available_movies(movies_dict)
        elif chosen_op == '5':
            dod.search_movies(movies_dict)
        elif chosen_op == '6':
            dod2.sbt_upgraded(projects_dict, terms_dict)
        elif chosen_op == '7':
            dod2.make_reservation(projects_dict, tickets_list, terms_dict, theatres_dict, "0")
        elif chosen_op == '8':
            dod2.seller_showt(tickets_list, terms_dict, projects_dict, list_of_users)
        elif chosen_op == '9':
            dod2.seller_ticket_delete(tickets_list, terms_dict, projects_dict, list_of_users)
        elif chosen_op == '10':
            dod2.seller_special_search(tickets_list, terms_dict, projects_dict, list_of_users)
        elif chosen_op == '11':
            dod2.make_reservation(projects_dict, tickets_list, terms_dict, theatres_dict, "1", bought_list)
        elif chosen_op == '12':
            dod2.selling_reserved(tickets_list, bought_list, projects_dict)
        elif chosen_op == '13':
            dod2.ticket_change(tickets_list, projects_dict, theatres_dict)
        elif chosen_op == '14':
            dod2.half_hour_before(projects_dict, tickets_list)
        else:
            print("molim vas izaberite jednu od ponudjenih opcija")


def menu_reg_men(list_of_users):
    while True:
        dod.options_reg_men()
        chosen_op = input()

        if chosen_op == '1':
            return
        elif chosen_op == '2':
            dod.change_info(list_of_users, index_current_user)

        elif chosen_op == '3':
            return -3  # ovo bi trebao da je izlaz iz aplikacije
        elif chosen_op == '4':
            registration(list_of_users, "prodavac")

        elif chosen_op == '5':
            registration(list_of_users, "menadzer")
        elif chosen_op == '6':
            dod.available_movies(movies_dict)
        elif chosen_op == '7':
            dod.search_movies(movies_dict)
        elif chosen_op == '8':
            dod2.sbt_upgraded(projects_dict, terms_dict)
        elif chosen_op == '9':
            dod2.add_projection_call(projects_dict, movies_dict, d_projects_dict)
        elif chosen_op == '10':
            dod2.change_projection(projects_dict, movies_dict)
        elif chosen_op == '11':
            dod2.delete_projection(projects_dict, d_projects_dict)
        elif chosen_op == '12':
            dod2.add_movie(movies_dict)
        elif chosen_op == '13':
            dod2.change_movie(movies_dict)
        elif chosen_op == '14':
            dod2.delete_movie(movies_dict)
        elif chosen_op == '15':
            dod2.reports(bought_list, projects_dict)
        elif chosen_op == '16':
            dod2.pull_termins_call(terms_dict, projects_dict)

        else:
            print("Molim vas izaberite jednu od ponudjenih opcija")


def username_list():
    for user in list_of_users:
        print(user)


def update_all():
    dod2.write_movies(movies_dict)
    dod2.write_terms(terms_dict)
    dod2.write_projects(projects_dict)
    dod2.write_d_projects(d_projects_dict)
    dod2.write_tickets(tickets_list, "karte.txt")
    dod2.write_tickets(bought_list, "kupljene.txt")  # ovo je za kupljene


if __name__ == "__main__":

    fajl = open("korisnici.txt", "r")
    list_of_users = fajl.readlines()

    list_of_users2 = []
    for line in list_of_users:
        rijeci = line.split("|")
        rijeci[4] = rijeci[4][:-1]  # da bi mako \n sa zadnjeg
        list_of_users2.append(rijeci)
    list_of_users = list_of_users2

    movies_dict = dod.open_movies("filmovi.txt")
    projects_dict = dod2.open_generic("projekcije.txt", dod2.projection_chars)
    terms_dict = dod2.open_generic("termini.txt", dod2.terms_chars_ret)
    theatres_dict = dod2.open_generic("Sale.txt", dod2.theater_chars)
    d_projects_dict = dod2.open_generic("izbrisane_projekcije.txt", dod2.projection_chars)
    tickets_list = dod2.pull_tickets()
    bought_list = dod2.pull_tickets_bought()

    fajl.close()

    starting_menu_unreg_user(list_of_users)

    # kad je sve zavrseno list_of_users se jednostavno sacuva
    dod.writing_user("korisnici.txt", list_of_users)
    update_all()
