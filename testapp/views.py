from django.contrib.contenttypes.models import ContentType
from django.http import JsonResponse
from .models import TestModel


def contenttype_test_view(request):
    """
    View that tests ContentType caching behavior.
    
    This view:
    1. Gets ContentType for TestModel
    2. Clears the ContentType cache
    3. Gets ContentType for TestModel again
    4. Compares if the IDs are equal
    """
    # First call to get_for_model
    a = ContentType.objects.get_for_model(TestModel)
    
    # Clear the cache
    ContentType.objects.clear_cache()
    
    # Second call to get_for_model after clearing cache
    b = ContentType.objects.get_for_model(TestModel)
    
    # Compare the IDs
    ids_equal = a.id == b.id
    
    return JsonResponse({
        'first_id': a.id,
        'second_id': b.id,
        'ids_equal': ids_equal,
        'first_pk': a.pk,
        'second_pk': b.pk,
    })