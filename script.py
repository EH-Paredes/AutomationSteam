from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver

def login_to_steam(username, password):
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://store.steampowered.com/login/")

    try:
        username_field = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='text']"))
        )
        username_field.send_keys(username)

        password_field = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='password']"))
        )
        password_field.send_keys(password)

        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "DjSvCZoKKfoNSmarsEcTS"))
        )
        login_button.click()

        print("Inicio de sesión exitoso.")
    except Exception as e:
        print("Error durante el inicio de sesión:", e)
    finally:
        return driver


def get_free_games(driver):
    driver.get("https://store.steampowered.com/search/?maxprice=free&specials=1")
    games = []
    try:
        rows = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".search_result_row"))
        )
        for row in rows:
            title = row.find_element(By.CSS_SELECTOR, ".title").text
            link = row.get_attribute("href")
            games.append((title, link))
    except Exception as e:
        print(f"No se ha encontrado ningún juego gratuito disponible en oferta")
    return games

def add_game_to_library(driver, game_link, game_title):
    try:
        driver.get(game_link)
        add_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a.btn_green_steamui.btn_medium[data-panel]"))
        )

        add_button.click()
        print(f"Juego añadido: {game_title}")
    except Exception as e:
        print(f"No se pudo añadir el juego {game_title}: {e}")

def add_free_games_to_library(driver, games):
    for title, link in games:
        add_game_to_library(driver, link, title)



if __name__ == "__main__":
    username = input("Introduce tu nombre de usuario de Steam: ")
    password = input("Introduce tu contraseña de Steam: ")

    driver = login_to_steam(username, password)

    free_games = get_free_games(driver)
    for title, link in free_games:
        print(f"- {title} ({link})")

    add_free_games_to_library(driver, free_games)


    driver.quit()
