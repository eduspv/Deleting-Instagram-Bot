from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

driver.get("https://www.instagram.com")

input("Faça login e pressione ENTER...")

driver.get("https://www.instagram.com/your_activity/interactions/likes")

while True:

    time.sleep(3)

    # entrar no modo selecionar
    try:
        select_span = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//span[normalize-space()='Selecionar']")
            )
        )

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_span)
        time.sleep(1)

        try:
            select_span.click()
        except:
            parent = select_span.find_element(By.XPATH, "./..")
            driver.execute_script("arguments[0].click();", parent)

    except Exception as e:
        print("Não encontrou botão selecionar:", e)
        break

    time.sleep(2)

    # pegar checkboxes
    checkboxes = driver.find_elements(
        By.XPATH,
        "//div[contains(@style, 'circle__outline')]"
    )

    if len(checkboxes) == 0:
        print("Nenhum comentário restante.")
        break

    max_delete = 10
    count = 0

    for box in checkboxes:

        if count >= max_delete:
            break

        try:
            clickable = box.find_element(By.XPATH, "./ancestor::*[@role='button'][1]")
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", clickable)

            try:
                clickable.click()
            except:
                driver.execute_script("arguments[0].click();", clickable)

            count += 1
            time.sleep(0.2)

        except:
            continue

    print("Selecionados:", count)

    time.sleep(2)

    # botão excluir
    delete_span = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//span[contains(text(),'Descurtir')]")
        )
    )

    delete_clickable = delete_span.find_element(
        By.XPATH, "./ancestor::*[@role='button'][1]"
    )

    try:
        delete_clickable.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", delete_clickable)

    time.sleep(2)

    # confirmação
    confirm_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[normalize-space()='Descurtir']/ancestor::button[1]")
        )
    )

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_button)
    time.sleep(1)

    try:
        confirm_button.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", confirm_button)

    print("10 comentários excluídos.")

    time.sleep(5)

driver.quit()