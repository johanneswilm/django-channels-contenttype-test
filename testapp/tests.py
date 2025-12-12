import json
from channels.testing import ChannelsLiveServerTestCase
from django.contrib.contenttypes.models import ContentType
from .models import TestModel


class ContentTypeCacheTestCase(ChannelsLiveServerTestCase):
    """
    Test case that demonstrates ContentType caching behavior using ChannelsLiveServerTestCase.

    This test case includes two tests that both hit the same view endpoint
    which tests ContentType.get_for_model() behavior before and after clearing the cache.
    """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

    def setUp(self):
        """Set up before each test."""
        # Clear the cache before each test to ensure clean state
        ContentType.objects.clear_cache()
        self.addCleanup(ContentType.objects.clear_cache)
        super().setUp()

    def test_contenttype_cache_first(self):
        """
        First test: Make a request to the view that tests ContentType caching.

        The view gets a ContentType, clears the cache, gets it again, and compares IDs.
        """
        # Make HTTP request to the test view
        import urllib.request
        import urllib.error

        url = f'{self.live_server_url}/contenttype-test/'

        try:
            with urllib.request.urlopen(url) as response:
                content = response.read()
                data = json.loads(content)

                # The IDs should be equal even after clearing the cache
                self.assertEqual(data['first_id'], data['second_id'],
                               f"ContentType IDs should be equal: first={data['first_id']}, second={data['second_id']}")
                self.assertTrue(data['ids_equal'],
                              "The view reports that IDs are not equal")

                print(f"Test 1 - ContentType IDs: first={data['first_id']}, second={data['second_id']}, equal={data['ids_equal']}")
        except urllib.error.HTTPError as e:
            self.fail(f"HTTP request failed with status {e.code}: {e.read().decode()}")
        except Exception as e:
            self.fail(f"Request failed: {str(e)}")

    def test_contenttype_cache_second(self):
        """
        Second test: Same as the first test, to verify consistent behavior.

        This test is identical to the first one and helps demonstrate that
        the behavior is consistent across multiple test runs.
        """
        # Make HTTP request to the test view
        import urllib.request
        import urllib.error

        url = f'{self.live_server_url}/contenttype-test/'

        try:
            with urllib.request.urlopen(url) as response:
                content = response.read()
                data = json.loads(content)

                # The IDs should be equal even after clearing the cache
                self.assertEqual(data['first_id'], data['second_id'],
                               f"ContentType IDs should be equal: first={data['first_id']}, second={data['second_id']}")
                self.assertTrue(data['ids_equal'],
                              "The view reports that IDs are not equal")

                print(f"Test 2 - ContentType IDs: first={data['first_id']}, second={data['second_id']}, equal={data['ids_equal']}")
        except urllib.error.HTTPError as e:
            self.fail(f"HTTP request failed with status {e.code}: {e.read().decode()}")
        except Exception as e:
            self.fail(f"Request failed: {str(e)}")
