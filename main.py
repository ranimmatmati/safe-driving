
from config import (
    PROJECT_ROOT,
    ENVIRONMENT,
    IS_COLAB,
    MODELS_DIR,
    DATA_DIR,
    OUTPUTS_DIR,
)


def check_project():
    print("=" * 40)
    print("   SAFE DRIVING RADAR")
    print("=" * 40)

    print(f"Environment : {ENVIRONMENT}")
    print(f"Running on Colab: {IS_COLAB}")
    print(f"Project path: {PROJECT_ROOT}")

    print("\nProject directories:")

    for folder in [MODELS_DIR, DATA_DIR, OUTPUTS_DIR]:
        print(f"- {folder.name}: {'OK' if folder.exists() else 'MISSING'}")


if __name__ == "__main__":
    check_project()
