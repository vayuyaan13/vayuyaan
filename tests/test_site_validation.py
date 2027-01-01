import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image
from scripts.check_site import social_preview_details, PageParser, OFFICIAL_SOCIAL_PROFILES, social_profile_errors

class PreviewRegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def image(self, name, size=(1200, 630), fmt="JPEG", color="blue", **kwargs):
        path = self.root / name
        Image.new("RGB", size, color).save(path, fmt, **kwargs)
        return path

    def test_real_jpeg(self):
        self.assertTrue(social_preview_details(self.image("valid.jpg")))

    def test_actual_size_not_metadata(self):
        with self.assertRaisesRegex(ValueError, "1200x630"):
            social_preview_details(self.image("wrong.jpg", size=(1200, 675)))

    def test_extension_cannot_spoof_format(self):
        with self.assertRaisesRegex(ValueError, "expected JPEG"):
            social_preview_details(self.image("fake.jpg", fmt="PNG"))

    def test_corruption_rejected(self):
        path = self.root / "broken.jpg"
        path.write_bytes(b"not an image")
        with self.assertRaises(OSError):
            social_preview_details(path)

    def test_identical_pixels_despite_distinct_names_and_metadata(self):
        a = self.image("a.jpg", comment=b"first")
        b = self.image("b.jpg", comment=b"second")
        c = self.image("c.jpg", color="red")
        self.assertEqual(social_preview_details(a), social_preview_details(b))
        self.assertNotEqual(social_preview_details(a), social_preview_details(c))

class OfficialProfileRegressionTests(unittest.TestCase):
    def parser(self, links, same_as):
        p = PageParser()
        p.feed("<footer>" + "".join(f'<a href="{url}">Profile</a>' for url in links) + "</footer>")
        p.jsonld_parts.append(json.dumps({"@type": "Organization", "name": "Vayuyaan", "sameAs": same_as}))
        return p

    def test_all_official_profiles(self):
        self.assertEqual(social_profile_errors(self.parser(OFFICIAL_SOCIAL_PROFILES, OFFICIAL_SOCIAL_PROFILES)), [])

    def test_missing_and_duplicate_footer_profiles(self):
        profiles = list(OFFICIAL_SOCIAL_PROFILES)
        self.assertTrue(social_profile_errors(self.parser(profiles[:-1] + profiles[:1], profiles)))

    def test_outdated_schema_profile(self):
        profiles = list(OFFICIAL_SOCIAL_PROFILES)
        outdated = profiles[:-1] + ["https://www.threads.com/@vayuyaan_official"]
        self.assertTrue(social_profile_errors(self.parser(profiles, outdated)))


if __name__ == "__main__":
    unittest.main()
