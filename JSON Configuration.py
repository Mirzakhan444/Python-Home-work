import json
import os


# ============================================================
# Configuration file
# ============================================================

CONFIG_FILE = "config.json"


# ============================================================
# Default configuration
# Used when config.json does not exist
# ============================================================

DEFAULT_CONFIG = {
    "application": {
        "name": "Student Management System",
        "version": "1.0.0"
    },
    "settings": {
        "theme": "light",
        "language": "English",
        "notifications": {
            "email": True,
            "sms": False
        }
    }
}


# ============================================================
# Create default configuration if file doesn't exist
# ============================================================

def create_default_config() -> None:
    with open(
        CONFIG_FILE,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            DEFAULT_CONFIG,
            file,
            indent=4
        )


# ============================================================
# Load configuration when program starts
# ============================================================

def load_config() -> dict:
    if not os.path.exists(CONFIG_FILE):
        print("config.json not found.")
        print("Creating default configuration...")

        create_default_config()

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as file:
        config = json.load(file)

    return config


# ============================================================
# Display configuration
# ============================================================

def display_config(config: dict) -> None:
    print("\n===== APPLICATION =====")
    print("Name:", config["application"]["name"])
    print("Version:", config["application"]["version"])

    print("\n===== SETTINGS =====")
    print("Theme:", config["settings"]["theme"])
    print("Language:", config["settings"]["language"])

    print("\n===== NOTIFICATIONS =====")
    print(
        "Email:",
        config["settings"]["notifications"]["email"]
    )

    print(
        "SMS:",
        config["settings"]["notifications"]["sms"]
    )


# ============================================================
# Modify one setting in memory
# ============================================================

def change_theme(
    config: dict,
    new_theme: str
) -> None:

    config["settings"]["theme"] = new_theme

    print(
        f"\nTheme changed in memory to: {new_theme}"
    )


# ============================================================
# Write updated configuration back to JSON
# ============================================================

def save_config(config: dict) -> None:
    with open(
        CONFIG_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            config,
            file,
            indent=4
        )

    print("Updated configuration saved.")


# ============================================================
# Main Program
# ============================================================

print("===== STARTING APPLICATION =====")

# Load configuration at startup
config = load_config()

# Display original configuration
display_config(config)


# ------------------------------------------------------------
# Read a nested setting
# ------------------------------------------------------------

email_notifications = (
    config["settings"]["notifications"]["email"]
)

print(
    "\nEmail notifications enabled:",
    email_notifications
)


# ------------------------------------------------------------
# Modify one setting in memory
# ------------------------------------------------------------

change_theme(config, "dark")


# Display modified configuration
print("\n===== AFTER MODIFICATION =====")
display_config(config)


# ------------------------------------------------------------
# Save updated configuration
# ------------------------------------------------------------

save_config(config)
