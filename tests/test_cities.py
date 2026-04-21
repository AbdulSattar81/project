import unittest

from app import cities


class CitiesTestCase(unittest.TestCase):
    def test_list_cities_has_seed_data(self) -> None:
        items = cities.list_cities()
        self.assertGreaterEqual(len(items), 3)

    def test_get_city_finds_known_slug(self) -> None:
        city = cities.get_city("chicago")
        self.assertIsNotNone(city)
        self.assertEqual(city["timezone"], "America/Chicago")

    def test_add_city_rejects_missing_fields(self) -> None:
        with self.assertRaises(ValueError):
            cities.add_city({"name": "Paris"})

    def test_add_city_adds_new_city(self) -> None:
        slug = "paris"
        existing = cities.get_city(slug)
        if existing is None:
            created = cities.add_city(
                {
                    "name": "Paris",
                    "slug": slug,
                    "country": "France",
                    "timezone": "Europe/Paris",
                }
            )
            self.assertEqual(created["slug"], slug)

        duplicate_payload = {
            "name": "Paris",
            "slug": slug,
            "country": "France",
            "timezone": "Europe/Paris",
        }
        with self.assertRaises(ValueError):
            cities.add_city(duplicate_payload)


if __name__ == "__main__":
    unittest.main()

