import logging

from pyrekordbox import Rekordbox6Database

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    logger.info("Start djbot: ")


def pyrecordbox_get_content() -> None:
    db = Rekordbox6Database()
    logger.info(f"db.get_content()[0]: {db.get_content()[0]}")

    # for content in db.get_content():
    #     logger.info(
    #         f"[get_content] Title: {content.Title}, Artist ID: {content.ArtistID}"
    #     )


def pyrecordbox_get_content2() -> None:
    db = Rekordbox6Database()
    content = db.get_content()[1000]

    # Afficher tous les attributs
    for key, value in content.__dict__.items():
        if not key.startswith("_") and value:  # Ignorer les attributs privés
            logger.info(f"{key}: {value}")


if __name__ == "__main__":
    main()
    pyrecordbox_get_content2()
