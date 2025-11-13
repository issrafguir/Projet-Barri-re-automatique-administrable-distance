import time
import RPi.GPIO as GPIO
from RPLCD.i2c import CharLCD
from mfrc522 import SimpleMFRC522
from adafruit_servokit import ServoKit
from time import sleep
from pad4pi import rpi_gpio

# Configuration des broches pour les LEDs
LED_VERTE = 17  # GPIO17
LED_ROUGE = 27  # GPIO27

# Configuration des touches du clavier
KEYPAD = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]

# Configuration des broches du clavier
ROW_PINS = [5, 6, 13, 19]  # GPIO5, GPIO6, GPIO13, GPIO19
COL_PINS = [12, 16, 20, 21]  # GPIO12, GPIO16, GPIO20, GPIO21

# Initialisation de l'écran LCD
lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1, cols=16, rows=2, dotsize=8, charmap='A02', auto_linebreaks=True)

# Initialisation des GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_VERTE, GPIO.OUT)
GPIO.setup(LED_ROUGE, GPIO.OUT)
GPIO.output(LED_VERTE, GPIO.LOW)
GPIO.output(LED_ROUGE, GPIO.LOW)

# Initialisation du lecteur RFID
reader = SimpleMFRC522()

# Initialisation de la bibliothèque ServoKit pour 16 canaux
kit = ServoKit(channels=16)

# Mot de passe correct pour le clavier
PASSWORD = [1, 2, 3, 4]
attempt = []
attempt_count = 0
MAX_ATTEMPTS = 3

def print_to_lcd(line1, line2=""):
    lcd.clear()
    lcd.write_string(line1)
    if line2:
        lcd.crlf()
        lcd.write_string(line2)

def add_id_to_file(id):
    with open('users.txt', 'a') as file:
        file.write(f"{id}\n")

def process_key(key):
    global attempt, attempt_count
    if key.isdigit():
        lcd.write_string('*')  # Affiche un astérisque pour chaque chiffre saisi
        attempt.append(int(key))  # Ajoute le chiffre saisi à la tentative
        if len(attempt) == 4:  # Si la longueur du mot de passe est atteinte
            if attempt == PASSWORD:  # Si le code est correct
                print_to_lcd("CODE Valide", "BIENVENU")
                GPIO.output(LED_VERTE, GPIO.HIGH)
                sleep(3)
                GPIO.output(LED_VERTE, GPIO.LOW)
                attempt.clear()  # Réinitialise la tentative après validation
                attempt_count = 0
            else:  # Si le code est incorrect
                attempt_count += 1
                print_to_lcd("CODE Invalide")
                GPIO.output(LED_ROUGE, GPIO.HIGH)
                sleep(1)
                GPIO.output(LED_ROUGE, GPIO.LOW)
                if attempt_count >= MAX_ATTEMPTS:  # Si les tentatives sont épuisées
                    trigger_alarm()
                else:  # Sinon, afficher le nombre de tentatives restantes
                    print_to_lcd(f"Encore {MAX_ATTEMPTS - attempt_count}", "tentative(s)")
                sleep(2)
                attempt.clear()  # Réinitialise la tentative après échec

def trigger_alarm():
    for _ in range(5):
        print_to_lcd("ALERTE POLICE", "INTRUSION")
        GPIO.output(LED_ROUGE, GPIO.HIGH)
        sleep(0.5)
        lcd.clear()
        GPIO.output(LED_ROUGE, GPIO.LOW)
        sleep(0.5)

def check_id_valid(id):
    try:
        with open('users.txt', 'r') as file:
            valid_ids = file.readlines()
            valid_ids = [line.strip() for line in valid_ids]
            return str(id).strip() in valid_ids
    except FileNotFoundError:
        print("Fichier des utilisateurs introuvable.")
        return False

def rfid_access():
    print("Approchez la carte...")
    lcd.write_string("Approchez carte")
    # Lire l'ID de la carte RFID
    id, text = reader.read()
    print(f"ID : {id}")
    print(f"Texte : {text}")

    lcd.clear()
    lcd.write_string(f"ID : {id}")

    # Vérification si l'ID est valide
    if check_id_valid(id):
        print("ID valide, ouverture de la barrière.")
        lcd.clear()
        lcd.write_string("Acces autorise")

        # Allumer la LED verte et éteindre la rouge
        GPIO.output(LED_VERTE, GPIO.HIGH)
        GPIO.output(LED_ROUGE, GPIO.LOW)

        # Déplacer le servo pour ouvrir la barrière (90° pour ouvrir)
        kit.servo[0].angle = 90
        time.sleep(2)  # Maintenir la barrière ouverte pendant 2 secondes

        # Retourner le servo à 0° pour fermer la barrière
        kit.servo[0].angle = 0

        # Éteindre la LED verte après l'ouverture
        GPIO.output(LED_VERTE, GPIO.LOW)
    else:
        print("ID invalide, accès refusé.")
        lcd.clear()
        lcd.write_string("Acces refuse")
        lcd.crlf()
        lcd.write_string("Entrer code secret")
        GPIO.output(LED_VERTE, GPIO.LOW)
        GPIO.output(LED_ROUGE, GPIO.HIGH)
        add_id_to_file(id)  # Ajoute l'ID au fichier

# Configuration du clavier
factory = rpi_gpio.KeypadFactory()
keypad = factory.create_keypad(keypad=KEYPAD, row_pins=ROW_PINS, col_pins=COL_PINS)
keypad.registerKeyPressHandler(process_key)

# Programme principal
try:
    print_to_lcd("Choisir une méthode", "Code ou RFID")
    while True:
        if attempt_count < MAX_ATTEMPTS:
            rfid_access()
        sleep(3)  # Pause entre l'accès RFID et l'accès clavier

except KeyboardInterrupt:
    print("\nProgramme interrompu.")

finally:
    lcd.clear()
    GPIO.cleanup()


