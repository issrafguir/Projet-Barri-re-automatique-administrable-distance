#  Barrière Automatique Administrable à Distance

## Objectif du Projet
Développer un système de contrôle d’accès sécurisé avec ouverture automatique de barrière, intégrant RFID et interface utilisateur via écran LCD.

- Contrôle automatique de la barrière via **RFID**  
- Validation des utilisateurs non autorisés via **code PIN**  
- Affichage dynamique sur **écran LCD 16x2 I2C**  
- Gestion centralisée des badges et codes dans une **base de données**  
- Simulation possible via **Wokwi** 

---
## Fonctionnalités

- Ouverture **automatique** de la barrière pour les utilisateurs autorisés  
- Les utilisateurs **non autorisés** doivent entrer un **code PIN secret**  
- Gestion et ajout des utilisateurs autorisés dans la **base de données**  
- Indication visuelle via **LED rouge (accès refusé) / LED verte (accès autorisé)**  
- Simulation et test sur **Wokwi** pour validation avant déploiement réel  

---

## Matériel Utilisé

| Composant          | Modèle                  | Rôle                                           |
|-------------------|------------------------|-----------------------------------------------|
| Raspberry Pi       | 3B+                    | Unité centrale et contrôle du système         |
| Module RFID        | RC522                  | Lecture des badges RFID                        |
| Servo Moteur       | SG90                    | Ouverture et fermeture de la barrière        |
| Driver PWM         | PCA9685                | Pilotage du servomoteur                       |
| Écran LCD          | 16x2 I2C               | Affichage des messages et instructions        |
| Clavier à membrane | 4x4                    | Entrée du code PIN pour les utilisateurs non autorisés |
| LEDs               | Rouge & Vert           | Indicateurs de statut de la barrière         |

---

## Connexions Électriques

| Composant          | Broche Raspberry Pi       | Protocole / Fonction                        |
|-------------------|-------------------------|---------------------------------------------|
| Module RFID RC522  | SDA/MOSI/MISO/SCK/GND   | SPI                                         |
| Servo SG90         | PWM via PCA9685          | PWM                                         |
| PCA9685            | SDA/SCL                  | I2C                                         |
| LCD 16x2 I2C       | SDA/SCL                  | I2C                                         |
| Clavier à membrane | GPIO                    | Lecture matricielle                          |
| LEDs               | GPIO                    | Indication visuelle                           |

---



## Logiciel

- **Langage** : Python  
- **Librairies principales** :
  - `RPi.GPIO` pour la gestion des GPIO  
  - `MFRC522` pour le module RFID  
  - `Adafruit_PCA9685` pour le servo  
  - `I2C_LCD_driver` pour l’affichage LCD  

---

## Installation

1. Cloner le projet :  
```bash
git clone https://github.com/issrafguir/Projet-Barri-re-automatique-administrable-distance.git
