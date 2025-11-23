
import time
import pyautogui as pg

vhod = {
    'Mine8': ['034582'],
    'Sash09': ['350042'],
    'Okin34n': ['630035'],
    'Lin400': ['440359'],
    'Okr001': ['043832'],
}
pg.alert(text="Добро пожаловать на какой-то сайт!",title="Вход на какой-то сайт",button="Войдти")
otvet = pg.confirm(text="У вас есть профиль?",title="Вход на какой-то сайт",buttons=['Да','Нет'])
if otvet == 'Да':
    login = pg.prompt(text="Введите свой логин:",title="Вход на какой-то сайт")
    parol = pg.password(text="Введите свой пароль:",title="Вход на какой-то сайт")
    print(login,parol)
    if login in vhod and vhod[login][0] == parol:
        pg.alert(text="Вход успешный!", title="Вход на какой-то сайт")
    else:
        pg.alert(text="Ошибка входа", title="Вход на какой-то сайт")





# if login in vhod and vhod[login] == parol:
# if login in vhod and vhod[parol] == login:
# if login in vhod and parol == vhod[login]:
# if login in vhod and login == vhod[parol]:
# if login in vhod and vhod[login] == parol:













