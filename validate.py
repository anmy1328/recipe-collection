"""Check recipe structure and local photo references before deployment."""
import json
from pathlib import Path
from urllib.parse import urlparse
root = Path(__file__).resolve().parent
recipes = json.loads((root / 'data/recipes.json').read_text())
assert isinstance(recipes, list), 'Recipes must be a list'
ids = set()
for recipe in recipes:
    for key in ('id', 'title', 'category', 'addedAt'):
        assert isinstance(recipe.get(key), str) and recipe[key].strip(), f'Missing {key}'
    assert recipe['id'] not in ids, 'Duplicate recipe ID'
    ids.add(recipe['id'])
    assert isinstance(recipe['steps'], list) and all(isinstance(s, str) and s for s in recipe['steps'])
    assert isinstance(recipe['ingredients'], list)
    for ingredient in recipe['ingredients']:
        assert isinstance(ingredient.get('name'), str) and ingredient['name']
        assert isinstance(ingredient.get('amount'), str)
    assert isinstance(recipe.get('cookingMethods'), list) and recipe['cookingMethods'], 'Missing cooking methods'
    assert all(isinstance(m, str) and m.strip() for m in recipe['cookingMethods'])
    if recipe.get('image'):
        path = (root / recipe['image']).resolve()
        assert path.is_relative_to(root / 'images') and path.is_file(), 'Invalid or missing photo'
    if recipe.get('source'):
        assert urlparse(recipe['source']['url']).scheme == 'https', 'Source must use HTTPS'
print(f'Validated {len(recipes)} recipes.')
