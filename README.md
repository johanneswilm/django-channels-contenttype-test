# Django Channels ContentType Test Project

This is a minimal viable example of a Django Channels project demonstrating ContentType caching behavior with `ChannelsLiveServerTestCase`.

This is to show that the ContentTtype cache is not adequately cleared between tests when using `ChannelsLiveServerTestCase`.

## What This Project Tests

This project includes a view (`contenttype_test_view`) that:

1. Calls `a = ContentType.objects.get_for_model(TestModel)`
2. Calls `ContentType.objects.clear_cache()`
3. Calls `b = ContentType.objects.get_for_model(TestModel)`
4. Compares whether `a.id == b.id`

The test case (`ContentTypeCacheTestCase`) uses `ChannelsLiveServerTestCase` to run two tests that both make HTTP requests to this view.

## Setup Instructions

### 1. Create a Virtual Environment

```bash
cd /home/johannes/src/django-channels-contenttype-test
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Running the Tests

Run the tests using Django's test runner:

```bash
python manage.py test testapp.tests.ContentTypeCacheTestCase
```

Or run all tests:

```bash
python manage.py test
```

### Expected Output

The tests should pass, and you'll see output similar to:

```
Test 1 - ContentType IDs: first=X, second=X, equal=True
Test 2 - ContentType IDs: first=X, second=X, equal=True
```

Both tests verify that the ContentType ID remains the same even after clearing the cache, which is the expected behavior since ContentType objects are tied to the database.

## Running the Development Server

If you want to manually test the view:

```bash
python manage.py runserver
```

Then visit: `http://127.0.0.1:8000/contenttype-test/`

You should see a JSON response like:

```json
{
    "first_id": 7,
    "second_id": 7,
    "ids_equal": true,
    "first_pk": 7,
    "second_pk": 7
}
```

## Key Components

### TestModel (`testapp/models.py`)

A simple Django model used for testing ContentType functionality.

### contenttype_test_view (`testapp/views.py`)

The view that performs the ContentType caching test:
- Gets ContentType for TestModel
- Clears the cache
- Gets ContentType again
- Returns comparison results as JSON

### ContentTypeCacheTestCase (`testapp/tests.py`)

A `ChannelsLiveServerTestCase` with two tests:
- `test_contenttype_cache_first`: First test hitting the view
- `test_contenttype_cache_second`: Second test hitting the same view

Both tests verify that the ContentType IDs remain consistent.

## Technical Details

- **Django Version**: 4.2+
- **Channels Version**: 4.0+
- **Database**: SQLite (default)
- **Test Framework**: Django's built-in test framework with Channels extensions

## Purpose

This minimal example can be used to:
- Understand how ContentType caching works in Django
- Test ContentType behavior in a Channels environment
- Verify that ContentType IDs remain stable across cache clears
- Demonstrate proper usage of `ChannelsLiveServerTestCase`

## Notes

- The ContentType cache is an in-memory cache that speeds up repeated lookups
- Clearing the cache forces Django to re-query the database
- The ID should remain the same because it's the primary key in the database
- `ChannelsLiveServerTestCase` starts a live server for each test class, allowing real HTTP requests
